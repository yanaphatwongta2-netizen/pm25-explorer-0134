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

- **แหล่งข้อมูลหลัก:** ระบบรายงานสถานการณ์คุณภาพอากาศ **Air4Thai** โดยกรมควบคุมมลพิษ (Pollution Control Department: PCD)
  - เว็บไซต์: https://air4thai.pcd.go.th/
  - API endpoint ข้อมูลรายชั่วโมงล่าสุด: `http://air4thai.pcd.go.th/services/getNewAQI_JSON.php` (redirect ไป `https://air4thai.pcd.go.th/services/getNewAQI_JSON.php`)
- **ผลตรวจ `robots.txt`:** ตรวจสอบเมื่อ 1 ธันวาคม 2569 ผ่าน `http://air4thai.pcd.go.th/robots.txt` (redirect ไป `https://air4thai.pcd.go.th/robots.txt`) พบว่าเซิร์ฟเวอร์ตอบ **HTTP 404 Not Found** (ไม่มีไฟล์ `robots.txt`) และ `urllib.robotparser.RobotFileParser.can_fetch()` คืนค่า **`True`** สำหรับ `User-Agent` ของโครงการ (`pm25-explorer/0.1`)
- **เงื่อนไขการใช้งานและการอ้างอิงแหล่งที่มา:**
  - ใช้ข้อมูลเพื่อการศึกษาและการวิเคราะห์ในรายวิชา Data Science Toolbox โดยไม่นำไปใช้ในเชิงพาณิชย์
  - อ้างอิงแหล่งที่มาทุกครั้งเป็น **กรมควบคุมมลพิษ (Air4Thai, Pollution Control Department)**
  - ดึงข้อมูลอย่างสุภาพโดยส่ง `User-Agent` ที่ระบุตัวตนชัดเจน ไม่ส่งคำขอถี่เกินความจำเป็น (เว้นระยะอย่างน้อย 1 ชั่วโมงต่อครั้งตามรอบการอัปเดตของสถานี) และเคารพ error ถาวร (ไม่ retry 4xx ยกเว้น 429)

## การแบ่งภูมิภาค (จังหวัด → ภาค)

- โครงการใช้ **การแบ่ง 6 ภาคตามเกณฑ์ราชบัณฑิตยสถาน** (`เหนือ`, `ตะวันออกเฉียงเหนือ`, `กลาง`, `ตะวันออก`, `ตะวันตก`, `ใต้`) ตลอดทั้งโครงการ เพื่อให้สอดคล้องกับตารางอ้างอิง `src/province_region.csv` (ครบทั้ง 77 จังหวัด) และไฟล์ตัวอย่างของรายวิชา (`data/sample/stations_sample.csv`)
- ในขั้นตอนโหลดข้อมูลจาก raw JSON (`src/load_duckdb.py`) มีการปรับชื่อจังหวัดให้เป็นมาตรฐานเดียวกัน ได้แก่ กำหนด `province = "กรุงเทพฯ"` สำหรับสถานีเครือข่าย กทม. (`station_type = 'BKK'`) ที่ไม่มีเครื่องหมายจุลภาคใน `areaTH`, ตัดคำนำหน้า `"จ."` และแก้คำสะกดเพี้ยนที่พบใน API (`กาฬสินธ์ุ` → `กาฬสินธุ์`, `ประจวบคิรีขันธ์` → `ประจวบคีรีขันธ์`)

## ผู้จัดทำ

- ชื่อ–สกุล: ญาณพัทธ์ วงศ์ตา
- รหัสนักศึกษา: 67114540134
