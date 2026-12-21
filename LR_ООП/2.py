classDiagram
    class CreditCard {
        -string number
        -int cvc
        +string owner_name
        #float balance
        +pay(amount)
        -check_pin(pin)
    }
