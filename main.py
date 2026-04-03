import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from fastapi import FastAPI
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
import requests


app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class DispatchDecision(BaseModel):
    department: str = Field(description='The target department. Must be exactly one of: "health", "maintenance", "safety"')
    urgency_level:int = Field(description="Representing how critical the issue is (1 to 5)")

class WebhookPayload(BaseModel):
    text: str

class DispatchLog(Base):
    __tablename__ = "dispatch_logs"

    id = Column(Integer, primary_key=True, index=True)
    original_text = Column(String)
    department = Column(String)
    urgency_level = Column(Integer)

Base.metadata.create_all(bind=engine)

@app.get("/health")
def test_endpoint():
    return{"status" : "dispatcher is alive"}

@app.post("/dispatch")
def test_dispatch(incomingData: WebhookPayload):
    llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash", temperature=0)
    parser = llm.with_structured_output(DispatchDecision)
    webhookUrl = os.getenv("N8N_WEBHOOK_URL")

    result = parser.invoke(incomingData.text)

    db = SessionLocal()
    new_log = DispatchLog(
        original_text=incomingData.text,
        department=result.department,
        urgency_level=result.urgency_level
    )

    dispatchPayload = {
        "original_text":incomingData.text,
        "department": result.department,
        "urgency": result.urgency_level
    }
    db.add(new_log)
    db.commit()

    try:
        requests.post(webhookUrl, json=dispatchPayload)
    except Exception as e:
        print(f"Failed to dispatch to n8n: {e}")
    db.close()

    return result

