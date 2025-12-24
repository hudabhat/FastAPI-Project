from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg2
import time
from psycopg2.extras import RealDictCursor
app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True #true is the default value

while True:
    try:
        conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='hudan18',cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("Database connection was successfull ;)")
        break
    except Exception as error:
        print("database connection was failed!")
        print("Error :" ,error)
        time.sleep(2)



my_posts = [{"title":"favorite movie", "content":"veer-zara","id":1},
            {"title":"favorite food", "content":"fast food","id":2}]

@app.get("/")
async def root():
    return {"message":"hello world to Huda"}

# @app.post("/createposts")
# def create_post(data: dict = Body(...)):
#     print(data)
#     return {"new posts": f"title: {data["title"]} , content : {data["content"]}"}

@app.get("/posts")
def get_posts():
    cursor.execute("""SELECT * from posts""")
    posts = cursor.fetchall()
    return{"data":posts}

# @app.post("/posts",status_code=status.HTTP_201_CREATED)
# def create_post(post : Post):
#     # print(new_post)
#     # #you can change your pydantic model to dictionary as well
#     # print(new_post.model_dump())
#     post_dict = post.model_dump()
#     post_dict['id'] = randrange(0,100000000)
#     my_posts.append(post_dict)
#     return {"data":post_dict}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(post : Post):
    cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s,%s,%s) RETURNING * """,
                   (post.title,post.content,post.published))
    new_post = cursor.fetchone()
    conn.commit()
    return {"data":new_post}

def find_id(id):
    for p in my_posts:
        if p["id"] == id:
            return p
        

# @app.get("/posts/latest")
# def get_latest_posts():
#     post = my_posts[len(my_posts)-1]
#     return {"details":post}

# @app.get("/posts/{id}")
# def get_post(id: int, response: Response): #fastapi will convert it to int if its not int.. it's a type of validation
#     post = find_id(int(id))
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {"message":f"post with id {id} not found"}
#     return {"post details":post}

@app.get("/posts/{id}")
def get_post(id:int):
    cursor.execute("""SELECT * FROM posts WHERE id = %s""",(str(id)))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    return {"post_detail":post}


def find_index_post(id):
    for i,p in enumerate(my_posts):
        if p["id"] == id:
            return i
        
# @app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_post(id : int):
#     idx = find_index_post(id)
#     if idx == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} doesn't exist")
#     my_posts.pop(idx)
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int):
    cursor.execute("""DELETE from posts where id = %s returning * """,(str(id)))
    del_post = cursor.fetchone()
    conn.commit()
    if del_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} doesn't exist")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# @app.put("/posts/{id}")
# def update_post(id:int, post:Post):
#     index = find_index_post(id)
#     if index == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     post_dict = post.model_dump()
#     post_dict["id"] = id

#     my_posts[index] = post_dict
#     return {"data":post_dict}

@app.put("/posts/{id}") 
def update_post(id:int, post: Post):
    cursor.execute('''UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING * ''',(post.title,post.content,post.published, str(id)))
    updated_post = cursor.fetchone()
    conn.commit()
    if updated_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    return {"data:":updated_post}

