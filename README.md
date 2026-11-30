# DS_Toolbox

ปฏิบัติการสัปดาห์ที่ 1: ตั้งค่าสภาพแวดล้อมและสร้าง repository โครงการ


### สิ่งที่ต้องมี

- Git
- Python 3.12
- [uv](https://docs.astral.sh/uv/)

### ติดตั้งสภาพแวดล้อม

เปิด terminal ในโฟลเดอร์ repository แล้วรัน:

```powershell
uv sync
```

ตรวจสอบว่าไลบรารีหลักพร้อมใช้งาน:

```powershell
uv run python -c "import pandas, duckdb, plotly, streamlit; print('พร้อมใช้งาน')"
```

เปิด JupyterLab ด้วย environment ของโครงการ:

```powershell
uv run jupyter lab
```

## โครงสร้าง repository

- `app/` — แอปพลิเคชันและเครื่องมือสำหรับนำเสนอผลการวิเคราะห์
- `notebooks/` — Jupyter Notebooks สำหรับทดลองและวิเคราะห์ข้อมูล
- `src/` — โค้ด Python ที่นำกลับมาใช้ซ้ำได้
- `environment.yml` และ `pyproject.toml` — รายการ dependencies ของโครงการ
- `uv.lock` — เวอร์ชัน dependencies ที่ uv ล็อกไว้

## แหล่งข้อมูล

- **Air4Thai (กรมควบคุมมลพิษ):** ข้อมูลสถานีและคุณภาพอากาศปัจจุบันจาก
  `https://air4thai.pcd.go.th/services/getNewAQI_JSON.php`
- เรียกเก็บ snapshot ด้วย `uv run python src/fetch_air4thai.py` สคริปต์ตรวจสอบ
  JSON และบันทึกไบต์คำตอบเดิมเป็นไฟล์มี timestamp ใน `data/raw/` ซึ่งถูก ignore
  โดย Git; ตั้งค่าเพิ่มเติมได้โดยคัดลอก `.env.example` เป็น `.env`
- หากต้องการเปรียบเทียบ snapshot อย่างน้อย 3 เวลา ให้รันคำสั่งเดิมอย่างน้อย
  3 ครั้งโดยเว้นระหว่างการรันไม่น้อยกว่า 1 ชั่วโมง ไฟล์แต่ละครั้งจะมี timestamp
  ของตนเองและอยู่ในเครื่องเท่านั้น
- สำรวจโครงสร้างและค่าที่ขาดหายได้ใน `notebooks/03_inspect_response.ipynb`
  ข้อมูลปัจจุบันเปลี่ยนแปลงตามเวลา ควรระบุเวลาที่ดึงและอ้างอิง Air4Thai/กรมควบคุม
  มลพิษเมื่อใช้ข้อมูลหรือเผยแพร่ผล และเรียก API อย่างสุภาพในความถี่ที่จำเป็นเท่านั้น

## ผู้จัดทำ

- ชื่อ–สกุล: ญาณพัทธ์ วงศ์ตา
- รหัสนักศึกษา: 67114540134
