from fastapi import FastAPI

app = FastAPI()


@app.get("/gitops")
def hello():
    return {"message": "Hello from GitOps v1"}
