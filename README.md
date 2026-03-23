# Genetic Algorithm

## Description

A Genetic Algorithm is an optimization technique in artificial intelligence that is inspired by natural evolution. It begins with many possible solutions, evaluates which solutions are better, combines the strongest ones, and repeats the process until a better solution is found. This method is useful when there are many possible answers and we want to discover a strong or near-best solution.

## How It Works

1. Create many possible solutions.
2. Measure how good each solution is.
3. Select the better solutions.
4. Combine and slightly change them to create new solutions.
5. Repeat the process for several generations.

## Examples

### 1. Campus Route Optimization at USM

A Genetic Algorithm can be used at the University of Southern Mindanao to find a shorter route for visiting buildings and departments across campus. For example, a campus staff member may need to go to the Main Gate, Library, Administration Building, Science Laboratory, College of Engineering and Information Technology, and Student Center. The algorithm can test many route orders and improve them until it finds a shorter path.

### 2. Exam Schedule Optimization at USM

A Genetic Algorithm can also be used at the University of Southern Mindanao to create a better exam schedule. It can test many timetable combinations and improve them to reduce room conflicts and prevent students from having overlapping exams on the same time slot.

## Demo Files

- `route_optimization_demo.py` shows a simple campus building and department route optimization example and lets the user enter custom names and coordinates.
- `exam_schedule_demo.py` shows a simple exam scheduling example and lets the user enter custom subjects, time slots, rooms, and student groups.

## Summary

Genetic Algorithms help solve problems by improving solutions step by step, similar to evolution. They are useful in route planning, scheduling, design, and other tasks that require optimization.
