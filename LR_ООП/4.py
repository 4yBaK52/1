classDiagram
    class Playlist {
        +string name
        +list~Song~ songs
    }
    class Song {
        +string title
        +int duration
    }

    Playlist "1" o-- "0..*" Song : содержит
