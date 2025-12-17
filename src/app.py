import streamlit as st
from pathlib import Path
import json
import csv
from io import StringIO
from csv_profiler.profile import basic_profile
from csv_profiler.render import render_markdown


st.set_page_config(page_title="Hello streamlit")

st.title("CSV Profiler")
st.caption("Upload csv export JSON & Markdown")

st.sidebar.header("Inputs")
source = st.sidebar.selectbox("Data source", ["Upload"])
st.write("Selected:", source)

uploaded = st.file_uploader("Upload a CSV", type=["csv"])
show_preview = st.checkbox("Show preview", value=True)

if uploaded is not None:
    text = uploaded.getvalue().decode("utf-8-sig")
    rows = list(csv.DictReader(StringIO(text)))
    
    if len(rows) == 0:
            st.error("The CSV File is Empty !!!!")
    if len(rows[0]) == 0:
        st.warning("There is no Header !!!!") 

    st.write("Filename:", uploaded.name)
    st.write("Rows loaded:", len(rows))

    n_rows = len(rows)
    n_cols = 0

    if n_rows > 0:
        n_cols = len(rows[0])

    cols = st.columns(2)
    cols[0].metric("Rows", n_rows)
    cols[1].metric("Columns", n_cols)

    if st.button("Generate report"):
        st.session_state["report"] = basic_profile(rows)

    report = st.session_state.get("report")
    if report is not None:
        st.subheader("Markdown preview")
        st.markdown(render_markdown(report))
        st.write("Rows:", report["summary"]["rows"])
        st.write("Cols:", report["summary"]["columns"])

        json_text = json.dumps(report, indent=2)
        md_text = render_markdown(report)
        cols = st.columns(4)
        l = cols[0]
        r = cols[1]
        l2 = cols[2]
        r2 = cols[3]
        l.download_button("Get JSON", data=json_text, file_name="report.json")
        r.download_button("Get Markdown", data=md_text, file_name="report.md")
        
        out_dir = Path("../outputs")
        out_dir.mkdir(parents=True, exist_ok=True)

        if l2.button("Get JSON to outputs"):
            (out_dir / "report1.json").write_text(json_text, encoding="utf-8")
            st.success("Saved outputs/report.json")

        if r2.button("Get Markdown to outputs"):
            (out_dir / "report.md").write_text(md_text, encoding="utf-8")
            st.success("Saved outputs/report.md")

        


    if show_preview:
        st.write(rows[:5])
else:
    st.info("Upload The csv here")

