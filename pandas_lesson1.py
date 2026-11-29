import pandas as pd

bom = pd.DataFrame({
    "物料编码": ["P001", "P002", None],
    "物料名称": ["电机", "螺钉", "支架"],
    "规格": ["24V", "M4×10", "铝合金"],
    "数量": [1, 0, 0],
    "单位": ["个", "个", "件"]
})

print(bom)
print("表格大小：", bom.shape)
print("列名：", bom.columns.tolist())
print("每列缺失数量：")
print(bom.isna().sum())

# 找出物料编码为空的行
missing_code = bom[bom["物料编码"].isna()]

# 找出数量小于或等于 0 的行
bad_quantity = bom[bom["数量"] <= 0]

print("编码缺失的物料：")
print(missing_code)

print("数量异常的物料：")
print(bad_quantity)