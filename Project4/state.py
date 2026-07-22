from typing_extensions import TypedDict

class SupportState(TypedDict):
    ticket: str
    category: str
    draft_response: str
    final_response: str
    approved: bool
    edit_instruction: str
    edited: bool