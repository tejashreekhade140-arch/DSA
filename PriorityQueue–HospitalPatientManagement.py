
class PriorityQueue:
    def __init__(self):
        self.patients = []

    # 1. Add Patient
    def enqueue(self, pid, name, priority):

        if priority not in [1, 2, 3]:
            print("Invalid priority!")
            return

        patient = (priority, pid, name)
        self.patients.append(patient)

        # Sort according to priority
        self.patients.sort(key=lambda x: x[0])

        print("Patient added successfully!")

    # 2. Display next patient
    def display_next(self):
        if len(self.patients) == 0:
            print("No patients waiting!")
        else:
            print("Next Patient:", self.patients[0])

    # 3. Remove patient after treatment
    def dequeue(self):
        if len(self.patients) == 0:
            print("No patients available!")
        else:
            patient = self.patients.pop(0)
            print("Treated Patient:", patient)

    # 4. Display all patients
    def display_all(self):
        if len(self.patients) == 0:
            print("No waiting patients!")
        else:
            print("Waiting Patients:")

            for patient in self.patients:
                print(patient)


# Main program
pq = PriorityQueue()

pq.enqueue(101, "Rahul", 3)
pq.enqueue(102, "Amit", 1)
pq.enqueue(103, "Sneha", 2)

print("\nNext Patient:")
pq.display_next()

print("\nAll Waiting Patients:")
pq.display_all()

print("\nAfter Treatment:")
pq.dequeue()

print("\nRemaining Patients:")
pq.display_all()
