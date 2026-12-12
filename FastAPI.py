from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Quest API")


class QuestCreate(BaseModel):
	hearts: int = Field(ge=1, le=3)


class Quest(QuestCreate):
	id: UUID


quests: dict[UUID, Quest] = {}


@app.post("/quests", response_model=Quest, status_code=status.HTTP_201_CREATED)
def create_quest(request: QuestCreate) -> Quest:
	quest = Quest(id=uuid4(), hearts=request.hearts)
	quests[quest.id] = quest
	return quest


@app.get("/quests/{quest_id}", response_model=Quest)
def get_quest(quest_id: UUID) -> Quest:
	quest = quests.get(quest_id)
	if quest is None:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quest not found")
	return quest
