import os

os.environ.setdefault("POLARS_SKIP_CPU_CHECK", "1")
import streamlit as st
import polars as pl
import sys
import day1 as day1
from advent_helper import read_line_file, read_intcode
st.set_page_config(layout="wide")
st.header("This is Advent of Code 2026 with visualizations")
st.page_link(page="https://adventofcode.com/2026/", label="2026")
cols = st.columns(2)
with cols[1]:
    day_input = st.selectbox(label="Day: ",options=range(1,25))
match day_input:
    case 1:
        dial = 50
        day1_list = read_line_file("2026","1","str")
        sorted_ids = day1.sort_dict_by_value(day1.count_ids_from_list(day1_list))
        day1_id_list = list(sorted_ids.keys())
        st.write(f"Popular ids {sorted_ids.keys()}")
        st.write(f"Popular ids {sorted_ids.values()}")
        st.write(f"First three ids multiplied:  {int(day1_id_list[0])*int(day1_id_list[1])*int(day1_id_list[2])}")
        st.write(f"Last three ids multiplied:  {int(day1_id_list[-1])*int(day1_id_list[-2])*int(day1_id_list[-3])}")