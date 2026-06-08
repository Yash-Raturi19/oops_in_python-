class student:
    def __init__(self ,roll_no,name,course,contact):
        self.roll_no=roll_no
        self.name=name
        self.course=course
        self.contact=contact

    def get_detail(self):
        D={
            'Roll_No' : self.roll_no,
            "name" : self.name,
            "Course" : self.course,
            "Contact" : self.contact
        }
        return D
        




















        