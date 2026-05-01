import java.util.*;

class Student {
    String name;
    ArrayList<Integer> marks = new ArrayList<>();

    int total() {
        int sum = 0;
        for (int m : marks) sum += m;
        return sum;
    }

    double average() {
        return total() / (double) marks.size();
    }
}

public class GradeTracker {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of students: ");
        int n = sc.nextInt();

        System.out.print("Enter number of subjects: ");
        int sub = sc.nextInt();

        ArrayList<Student> students = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            Student s = new Student();
            sc.nextLine();

            System.out.print("Enter student name: ");
            s.name = sc.nextLine();

            for (int j = 0; j < sub; j++) {
                System.out.print("Enter marks for subject " + (j + 1) + ": ");
                int m = sc.nextInt();
                s.marks.add(m);
            }

            students.add(s);
        }

        int highest = Integer.MIN_VALUE;
        int lowest = Integer.MAX_VALUE;
        int classTotal = 0;

        System.out.println("\n--- Student Details ---");

        for (Student s : students) {
            int total = s.total();
            double avg = s.average();

            System.out.println("\nName: " + s.name);
            System.out.println("Marks: " + s.marks);
            System.out.println("Total: " + total);
            System.out.println("Average: " + avg);

            classTotal += total;
            if (total > highest) highest = total;
            if (total < lowest) lowest = total;
        }

        System.out.println("\n--- Class Summary ---");
        System.out.println("Class Average: " + (classTotal / (double) students.size()));
        System.out.println("Highest Total: " + highest);
        System.out.println("Lowest Total: " + lowest);
    }
}