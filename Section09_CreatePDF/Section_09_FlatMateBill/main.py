import webbrowser

from fpdf import FPDF

class Bill:
    def __init__(self,amount, period):
        self.period = period
        self.amount = amount

class Flatmate():
    def __init__(self, name, days_in_house):
        self.name = name
        self.days_in_house = days_in_house

    def pays(self,bill, flatmate2):
        weight = self.days_in_house / (self.days_in_house + flatmate2.days_in_house)
        to_pay = bill.amount * weight
        return to_pay

class PdfReport:
    def __init__(self,filename):
        self.filename = filename

    def generate(self, flatemate1, flatemate2, bill):
        flatemate1_pay = str(round(flatemate1.pays(bill, flatemate2), 2))
        flatemate2_pay = str(round(flatemate2.pays(bill, flatemate2), 2))
        # Formate PDF
        pdf = FPDF(orientation="P", unit="pt", format="A4")
        pdf.add_page()

        # Add icon

        pdf.image('house.png',w=30,h=30)

        # Insert title
        pdf.set_font(family="Times", size=24, style="B")
        pdf.cell(w=0, h=80, txt="Flatmates Bill", border=0, align="C", ln=1)

        pdf.set_font(family="Times", size=14, style="B")
        # Insert Period label and value
        pdf.cell(w=150, h=40, txt="Period:", border=0)
        pdf.cell(w=150, h=40, txt=bill.period, border=0, ln=1)

        # Insert name and due amount of the first flatmate 1
        pdf.cell(w=150, h=40, txt=flatemate1.name, border=0)
        pdf.cell(w=150, h=40, txt=flatemate1_pay, border=0, ln=1)

        # Insert name and due amount of the first flatmate 2
        pdf.cell(w=150, h=40, txt=flatemate2.name, border=0)
        pdf.cell(w=150, h=40, txt=flatemate2_pay, border=0, ln=1)

        pdf.output(self.filename)

        webbrowser.open(self.filename)

the_bill = Bill(amount=120, period="March 2021")
jonh = Flatmate(name="John",days_in_house=20)
marry = Flatmate(name="Marry",days_in_house=25)

pay1 = jonh.pays(the_bill, flatmate2=marry)
pay2 = marry.pays(the_bill, flatmate2=jonh)

pdf_report = PdfReport(filename="Report1.pdf")
pdf_report.generate(flatemate1=jonh, flatemate2=marry, bill=the_bill)