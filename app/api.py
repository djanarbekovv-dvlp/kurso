from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid
from .generator import generate_arithmetic, generate_logic
from .db import save_result, get_all_results

router = APIRouter()

CURRENT = {}

class CheckIn(BaseModel):
    task_id: str
    answer: str

@router.get("/task")
def get_task():
    import random
    if random.choice([True, False]):
        text, ans = generate_arithmetic()
        ttype = "arith"
    else:
        text, ans = generate_logic()
        ttype = "logic"

    tid = str(uuid.uuid4())
    CURRENT[tid] = {"text": text, "answer": ans, "type": ttype}
    return {"task_id": tid, "task": text, "type": ttype}

@router.post("/check")
def check_answer(payload: CheckIn):
    rec = CURRENT.get(payload.task_id)
    if not rec:
        raise HTTPException(400, "Unknown task_id")

    correct = str(payload.answer).strip() == rec["answer"]
    points = 1 if correct else 0

    save_result(
        payload.task_id,
        rec["type"],
        rec["text"],
        rec["answer"],
        payload.answer,
        correct,
        points
    )

    return {"correct": correct, "correct_answer": rec["answer"], "points": points}



@router.get("/stats")
def stats():
    rows = get_all_results()

    return {
        "count": len(rows),
        "rows": [
            {
                "task_id": r[0],
                "task_type": r[1],
                "task_text": r[2],
                "correct_answer": r[3],
                "user_answer": r[4],
                "correct": bool(r[5]),
                "points": r[6],
            }
            for r in rows
        ]
    }
