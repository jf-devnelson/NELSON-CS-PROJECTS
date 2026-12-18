
public class Goods
{

    int code;
    String item;
    String category;
    double price;
    int quantity;
    double cost;

    void getCost()
    {
        cost = price * quantity;
    }


    void display()
    {
        System.out.println("GOODS DETAILS");
        System.out.println("-------------------------");
        System.out.println("Code: " + code);
        System.out.println("Item: " + item);
        System.out.println("Category: " + category);
        System.out.println("Price: " + price);
        System.out.println("Quantity: " + quantity);
        System.out.println("Cost: " + cost);
    }
}