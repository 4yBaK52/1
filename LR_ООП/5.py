classDiagram
    class Order {
        +string status
        +list~Product~ products
    }
    class Product {
        +string name
        +float price
    }
    class Deliverer {
        +float speed
    }
    class Courier {
        +call_client()
    }
    class Drone {
        +fly()
    }

    Order "1" *-- "1..*" Product : состоит из
    Deliverer "1" o-- "0..*" Order : выполняет
    Deliverer <|-- Courier
    Deliverer <|-- Drone
