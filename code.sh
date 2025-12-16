#report.awk
BEGIN {
    print "-----------------------------------------------"
    print "RollNo\tName\tTotal\tAverage\tGrade"
    print "-----------------------------------------------"
}

{
    total = $3 + $4 + $5
    avg = total / 3

    if (avg >= 90)
        grade = "A"
    else if (avg >= 75)
        grade = "B"
    else if (avg >= 60)
        grade = "C"
    else
        grade = "Fail"

    printf "%d\t%s\t%d\t%.2f\t%s\n", $1, $2, total, avg, grade
}

#students.txt
END {
    print "-----------------------------------------------"
}

101 Ravi 78 85 69
102 Sneha 88 90 92
103 Amit 60 55 58
104 Neha 95 89 93
