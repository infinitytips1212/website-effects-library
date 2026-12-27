"""Small, transparent CSV-to-figure helper; no AI-generated data."""
from io import BytesIO
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def csv_columns(data: bytes) -> list[str]:
    return list(pd.read_csv(BytesIO(data)).columns)

def plot_csv(data: bytes, x_column: str, y_column: str, kind: str="line", title: str="Research figure") -> bytes:
    frame=pd.read_csv(BytesIO(data))
    if x_column not in frame or y_column not in frame: raise ValueError("Selected columns are not present in the CSV.")
    if kind not in {"line","bar","scatter","hist"}: raise ValueError("Choose line, bar, scatter, or hist.")
    fig,ax=plt.subplots(figsize=(9,5))
    if kind=="line": ax.plot(frame[x_column],frame[y_column],marker="o")
    elif kind=="bar": ax.bar(frame[x_column].astype(str),frame[y_column])
    elif kind=="scatter": ax.scatter(frame[x_column],frame[y_column])
    else: ax.hist(pd.to_numeric(frame[y_column],errors="coerce").dropna(),bins=20)
    ax.set_title(title); ax.set_xlabel(x_column); ax.set_ylabel(y_column); fig.tight_layout()
    output=BytesIO(); fig.savefig(output,format="png",dpi=200,bbox_inches="tight"); plt.close(fig)
    return output.getvalue()
