from fastapi import APIRouter, UploadFile, File
import pandas as pd
import io

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    contents = await file.read()

    if file.filename.endswith(".csv"):
        df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
    elif file.filename.endswith(".xls") or file.filename.endswith(".xlsx"):
        df = pd.read_excel(io.BytesIO(contents))
    else:
        return {"error": "Unsupported file type"}

    # normalize columns
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # remove unnamed columns
    df = df.loc[:, ~df.columns.str.contains("^unnamed", case=False)]

    # numeric columns
    numeric_cols = df.select_dtypes(include="number").columns

    numeric_summary = {}
    for col in numeric_cols:
        numeric_summary[col] = {
            "sum": float(df[col].sum()),
            "avg": float(df[col].mean()),
            "max": float(df[col].max()),
            "min": float(df[col].min())
        }

    # 🔥 NEW EXTRA FIELDS
    response = {
        "filename": file.filename,
        "file_type": file.content_type,
        "rows": int(len(df)),
        "columns": df.columns.tolist(),
        "numeric_columns": numeric_cols.tolist(),
        "preview": df.head(5).to_dict(orient="records"),  # 👈 table preview
        "numeric_summary": numeric_summary
    }

    return response