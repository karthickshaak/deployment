# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "4a00fd07-fe26-4c9c-8d45-099b69fe964e",
# META       "default_lakehouse_name": "lakehouse",
# META       "default_lakehouse_workspace_id": "b1820805-0547-40b5-954e-defcc77a13ba",
# META       "known_lakehouses": [
# META         {
# META           "id": "4a00fd07-fe26-4c9c-8d45-099b69fe964e"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC create table lakehouse.dbo.products
# MAGIC (
# MAGIC     id int,
# MAGIC     product_name varchar(100)
# MAGIC );
# MAGIC 
# MAGIC insert into lakehouse.dbo.products
# MAGIC select 1,'laptop'

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
