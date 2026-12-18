public class executeGoods
{
    public static void main(String[] args)
    {

        Goods gds = new Goods();


        gds.code = 8239;
        gds.item = "Caviar";
        gds.category = "Food&Bevarage";
        gds.price = 10000;
        gds.quantity = 12;


        gds.getCost();


        gds.display();
    }
}