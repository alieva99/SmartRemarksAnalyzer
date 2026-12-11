from dataclasses import dataclass

@dataclass
class Remark:
    id: int
    project_id: int
    text_content: str
    status: str = "new"
