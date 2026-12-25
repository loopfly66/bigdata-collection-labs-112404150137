import pandas as pd

# 要求1：读取文件，删除空值，打印第一条记录
df = pd.read_csv("药品销售数据.csv")
df = df.dropna()
print("===== 要求1：去除空值后的第一条记录 =====")
print(df.iloc[0])

# 要求2：实收金额统计：最大值、最小值、均值、和、方差
amount = df["实收金额"]
print("\n===== 要求2：实收金额统计 =====")
print("最大值：", amount.max())
print("最小值：", amount.min())
print("均值：", amount.mean())
print("总和：", amount.sum())
print("方差：", amount.var())

# 要求3：添加单价、折扣两列（用 apply + lambda）
df["单价"] = df.apply(lambda row: row["应收金额"] / row["销售数量"], axis=1)
df["折扣"] = df.apply(lambda row: row["实收金额"] / row["应收金额"], axis=1)
print("\n===== 要求3：新增单价、折扣列，前5行预览 =====")
print(df[["应收金额","销售数量","实收金额","单价","折扣"]].head())

# 要求4：按商品名称分组，统计总销量，降序排序
sale_sum = df.groupby("商品名称")["销售数量"].sum()
sale_sum = sale_sum.sort_values(ascending=False)
print("\n===== 要求4：各商品总销量（降序） =====")
print(sale_sum)
