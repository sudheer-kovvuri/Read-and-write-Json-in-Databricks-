# Databricks notebook source
# MAGIC %md
# MAGIC ###Practice on JSON

# COMMAND ----------

# DBTITLE 1,reading a file to Json from DBFS
from pyspark.sql.types import *
schema=StructType([StructField("id",IntegerType()),
                   StructField("name",StringType())])
df=spark.read.json("dbfs:/FileStore/dbfs/Sample_2.json",schema,multiLine=True)

df.show()

# COMMAND ----------

# DBTITLE 1,reading a file to Json from  Json
from pyspark.sql.types import *
schema=StructType([StructField("id",IntegerType()),
                   StructField("name",StringType())])
df=spark.read.json("dbfs:/FileStore/json/Sample_2.json",schema)
df.show()

# COMMAND ----------

# DBTITLE 1,write file to Json
schema=["id","name","age"]
data=[(1,"sudheer",45),(2,"moon",30),(3,"victor",43)]
df=spark.createDataFrame(data,schema)
df.show()
df.printSchema()

# COMMAND ----------

df.write.json("dbfs:/FileStore/json/writejson.Sample_2.json")

# COMMAND ----------

df1=spark.read.json("dbfs:/FileStore/json/writejson.Sample_2.json")
df1.show()

# COMMAND ----------

df.write.json("dbfs:/FileStore/json/writejson.Sample_2.json",mode="append")

# COMMAND ----------

df1=spark.read.json("dbfs:/FileStore/json/writejson.Sample_2.json")
df1.show()