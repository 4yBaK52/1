classDiagram
    class User {
        +int id
        +string username
        +create_post(content)
    }
    class Post {
        +int id
        +string content
        +datetime created_at
        +add_comment(text)
    }
    class Comment {
        +int id
        +string text
        +datetime created_at
    }

    User "1" *-- "0..*" Post : публикует
    Post "1" *-- "0..*" Comment : содержит
