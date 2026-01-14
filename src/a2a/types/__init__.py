from pydantic import BaseModel

class Task(BaseModel):
    pass

class Message(BaseModel):
    pass

class AgentCard(BaseModel):
    pass

class AgentCapabilities(BaseModel):
    pass

class AgentSkill(BaseModel):
    pass

class TaskState(BaseModel):
    pass

class TaskStatus(BaseModel):
    pass

class TextPart(BaseModel):
    pass

class Part(BaseModel):
    pass

class Role(BaseModel):
    pass

class AgentExtension(BaseModel):
    pass

# Re-export existing types (if they exist and are needed, but for now just the missing ones)
# Ideally we would export PaymentRequest etc too if they are used via a2a.types
from .payment_request import PaymentRequest, PaymentResponse, PaymentItem
from .mandate import IntentMandate, CartMandate, PaymentMandate
from .payment_receipt import PaymentReceipt
