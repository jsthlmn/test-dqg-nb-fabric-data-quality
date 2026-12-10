# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "ff394eb3-7440-4a9a-ac84-6f5fb0a3b309",
# META       "default_lakehouse_name": "SILVER_LH_DATAGOVERNANCE",
# META       "default_lakehouse_workspace_id": "0541636a-e0e1-4ebb-968c-bfd0455d44a3",
# META       "known_lakehouses": [
# META         {
# META           "id": "ff394eb3-7440-4a9a-ac84-6f5fb0a3b309"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Cell 1 - Baca Variable Library
VL_NAME = "TEST_CICD_Variable_Library"

vl = notebookutils.variableLibrary.getLibrary(VL_NAME)

print("ENV_NAME                    :", vl.ENV_NAME)
print("WORKSPACE_ID                :", vl.WORKSPACE_ID)
print("SILVER_LH_DATAGOVERNANCE_ID :", vl.SILVER_LH_DATAGOVERNANCE_ID)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Cell 2 - Konteks runtime (cek active value set dan auto-binding default lakehouse)
ctx = notebookutils.runtime.context

for key in sorted(ctx.keys()):
    if "workspace" in key.lower() or "lakehouse" in key.lower():
        print(f"{key:35}: {ctx[key]}")

current_ws = ctx.get("currentWorkspaceId")

if current_ws is None:
    print("\nKunci currentWorkspaceId tidak ditemukan; cek daftar kunci di atas.")
elif vl.WORKSPACE_ID != current_ws:
    print("\nPERINGATAN: WORKSPACE_ID di Variable Library berbeda dengan workspace notebook.")
    print("Cek active value set sebelum menjalankan Cell 3.")
else:
    print("\nOK: WORKSPACE_ID sama dengan workspace notebook.")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Cell 3 - Test write (jalankan hanya jika Cell 2 menunjukkan OK)
from datetime import datetime

test_path = (
    f"abfss://{vl.WORKSPACE_ID}@onelake.dfs.fabric.microsoft.com/"
    f"{vl.SILVER_LH_DATAGOVERNANCE_ID}/Files/zz_test_variable_library"
)

df = spark.createDataFrame(
    [(vl.ENV_NAME, vl.WORKSPACE_ID, datetime.now().isoformat())],
    ["env_name", "workspace_id", "written_at"],
)

df.write.mode("overwrite").format("delta").save(test_path)

print("Ditulis ke:", test_path)
display(spark.read.format("delta").load(test_path))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Cell 4 - Hapus folder test
notebookutils.fs.rm(test_path, True)
print("Folder test dihapus:", test_path)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# test

# CELL ********************

# cell

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("versi 2 - skenario alur normal")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("versi 3 - skenario tiga akun - 2026-12-10")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

