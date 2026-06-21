from pydantic import BaseModel

class UserRequest(BaseModel):
    username: str
    password: str


class UserInfoRequest(BaseModel):
    bio: str
    avatar: str

class ChangePasswordRequest(BaseModel):
    oldPassword: str
    newPassword: str