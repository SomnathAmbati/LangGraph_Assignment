from typing_extensions import TypedDict


class WritingState(TypedDict):
    topic: str

    draft: str

    feedback: str

    approved: bool

    revision: int