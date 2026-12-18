import sys, duckdb

con = duckdb.connect("gtm.duckdb")
arg = sys.argv[1]
sql = open(arg).read() if arg.endswith(".sql") else arg
result = con.sql(sql)
if result is not None:
    result.show()
else:
    print("Done.")