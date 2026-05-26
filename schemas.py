from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    user_id: int
    name: str
    color: str
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: int
    name: str
    color: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskReminders(BaseModel):
    task_id: int
    user_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None


class ReadTaskReminders(BaseModel):
    task_id: int
    user_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    category_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: int
    category_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserNotificationPreferences(BaseModel):
    user_id: int
    reminders_enabled: int
    overdue_alerts_enabled: int
    theme: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserNotificationPreferences(BaseModel):
    user_id: int
    reminders_enabled: int
    overdue_alerts_enabled: int
    theme: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskReminders(BaseModel):
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskRemindersId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserNotificationPreferences(BaseModel):
    user_id: Union[int, float] = Field(...)
    reminders_enabled: Union[int, float] = Field(...)
    overdue_alerts_enabled: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserNotificationPreferencesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    reminders_enabled: Union[int, float] = Field(...)
    overdue_alerts_enabled: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_task_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
