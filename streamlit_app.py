#   streamlit run streamlit_app.py

import json
import streamlit as st
from langchain_core.messages import HumanMessage, ToolMessage
from agent_core import build_graph

st.title("LangGraph Agent — Web Search")
st.write("Ask any question. The agent decides whether to search the web, then answers.")

question = st.text_input("Your question:", placeholder="What is the latest news about AI?")

if st.button("Run Agent") and question.strip():

    app       = build_graph()
    steps_log = []
    sources   = []

    with st.status("Agent is working...", expanded=True) as status:
        for step in app.stream({"messages": [HumanMessage(question)]}):
            node_name   = list(step.keys())[0]
            node_output = list(step.values())[0]
            steps_log.append((node_name, node_output))

            if node_name == "agent":
                msg = node_output["messages"][-1]
                if msg.tool_calls:
                    query = msg.tool_calls[0]["args"].get("query", "")
                    st.write(f"**Agent** → searching: `{query}`")
                else:
                    st.write("**Agent** → ready to give final answer")

            elif node_name == "tools":
                for msg in node_output["messages"]:
                    if isinstance(msg, ToolMessage):
                        try:
                            results = json.loads(msg.content)
                            for r in results:
                                sources.append({
                                    "title": r.get("title") or r["url"],
                                    "url":   r["url"],
                                })
                        except Exception:
                            pass
                st.write(f"**Web search** → retrieved {len(sources)} source(s)")

        status.update(label=f"Done — {len(steps_log)} step(s)", state="complete")

    # Final answer
    answer = steps_log[-1][1]["messages"][-1].content

    st.markdown("---")
    st.markdown("**Answer:**")
    st.markdown(answer)

    # Sources
    if sources:
        st.markdown("---")
        st.markdown("**Sources used:**")
        for s in sources:
            st.markdown(f"- [{s['title']}]({s['url']})")