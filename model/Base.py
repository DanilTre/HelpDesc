from connection.connect import *

class Base(Model):
    class Meta:
        database = connect()