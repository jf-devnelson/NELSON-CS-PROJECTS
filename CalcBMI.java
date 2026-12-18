public class CalcBMI {

    public static void main(String[] args) {

        String name = "Jonathan";
        int age = 36;
        String area = "Kandara";
        String gender = "Male";
        String mobile = "0720111111";
        double weight = 56;
        double height = 1.5;

        double bmi = weight / (height * height);

        String status;

        if (bmi <= 18.5) {
            status = "Underweight";
        }
        else if (bmi <= 24.9) {
            status = "Healthy";
        }
        else if (bmi <= 29.9) {
            status = "Overweight";
        }
        else if (bmi <= 39.9) {
            status = "Obese";
        }
        else {
            status = "Severe Obese";
        }

        System.out.println("Check HOSPITAL");

        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("Area: " + area);
        System.out.println("Gender: " + gender);
        System.out.println("Mobile: " + mobile);
        System.out.println("Weight: " + weight + " kg");
        System.out.println("Height: " + height + " m");

        System.out.println("BMI = " + bmi);

        System.out.println("Status = " + status);

    }

}