from model.Base import *
from model.Category import Category
from model.KnowledgeBase import KnowledgeBase
from model.Task import Task
from model.User import User

connect().create_tables(
    [
        User,
        Task,
        Category,
        KnowledgeBase

    ]
)