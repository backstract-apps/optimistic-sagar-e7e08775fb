from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Lists(BaseModel):
    id: int
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None


class ReadLists(BaseModel):
    id: int
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    id: int
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None


class ReadTasks(BaseModel):
    id: int
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True




class PostLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
