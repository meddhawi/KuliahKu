from datetime import datetime, time
from zoneinfo import ZoneInfo

import streamlit as st

import storage

WIB = ZoneInfo("Asia/Jakarta")
def save_status(task_id, widget_key):
    storage.set_status(task_id, st.session_state[widget_key])


st.set_page_config(page_title="KuliahKu")
storage.initialize()
st.title("KuliahKu")
names = {row["id"]: row["name"] for row in storage.courses()}
course = st.selectbox("Mata kuliah", list(names), format_func=names.get)

with st.form("new_task", clear_on_submit=True):
    st.subheader("Tambah tugas")
    title = st.text_input("Judul tugas")
    day = st.date_input("Tanggal tenggat (opsional)", value=None)
    hour = st.time_input("Jam tenggat (WIB)", value=time(23, 59))
    if st.form_submit_button("Simpan tugas"):
        try:
            storage.add_task(course, title, datetime.combine(day, hour, WIB) if day else None)
        except ValueError as error:
            st.error(str(error))
        else:
            st.success("Tugas tersimpan.")

st.subheader("Daftar tugas")
rows = storage.tasks(course)
if not rows:
    st.info("Belum ada tugas untuk mata kuliah ini.")
for row in rows:
    with st.container(border=True):
        st.text(row["title"])
        deadline = "Belum terkonfirmasi"
        if row["due_at"]:
            local = datetime.fromisoformat(row["due_at"]).astimezone(WIB)
            deadline = local.strftime("%d/%m/%Y %H:%M WIB")
        st.caption(f"Tenggat · {deadline}")
        key = f"status_{row['id']}"
        st.selectbox(
            "Status", storage.STATUSES,
            index=storage.STATUSES.index(row["status"]),
            key=key, on_change=save_status, args=(row["id"], key),
        )
