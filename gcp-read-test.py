spark.conf.set("fs.gs.project.id", dbutils.secrets.get("gcp_scope", "project_id"))
spark.conf.set("fs.gs.auth.service.account.enable", "true")
spark.conf.set("fs.gs.auth.service.account.email", dbutils.secrets.get("gcp_scope", "client_email"))
spark.conf.set("fs.gs.auth.service.account.private.key.id", dbutils.secrets.get("gcp_scope", "private_key_id"))
spark.conf.set("fs.gs.auth.service.account.private.key", dbutils.secrets.get("gcp_scope", "private_key"))

base = "gs://parkinson_dataset/raw"

questionnaires = (spark.read
    .option("multiLine", True)
    .json(f"{base}/questionnaires/"))

patients = spark.read.option("multiLine", True).json(f"{base}/patients/")
movement = spark.read.option("multiLine", True).json(f"{base}/movement/")

display(questionnaires.limit(10))
questionnaires.printSchema()
print(questionnaires.count())