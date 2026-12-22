from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from accounts.models import AgentProfile
from core.models import Enquiry
from transactions.models import Transaction


class Command(BaseCommand):
    help = "Create demo admin, agents, enquiries and transactions (Gujarat sample data)."

    def handle(self, *args, **opts):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@lionlink.in", "Admin@12345")

        agents = [
            ("riya", "Riya", "Patel", "Rajkot", "GJ/RERA/2210"),
            ("karan", "Karan", "Mehta", "Ahmedabad", "GJ/RERA/3178"),
            ("zoya", "Zoya", "Shaikh", "Surat", "GJ/RERA/4402"),
        ]
        today = date.today()
        deals = [
            ("3 BHK, Kalawad Road", "Rajkot", "Hiren Joshi", "sale", "7800000", "2.0"),
            ("Showroom, Race Course Ring Road", "Rajkot", "Anand Traders", "rent", "1200000", "5.0"),
            ("4 BHK Villa, Bopal", "Ahmedabad", "Nisha Desai", "sale", "14500000", "1.5"),
            ("2 BHK, Vesu", "Surat", "Imran Qureshi", "sale", "5600000", "2.0"),
            ("Office, SG Highway", "Ahmedabad", "Brightline Pvt Ltd", "rent", "2400000", "4.0"),
        ]
        for i, (u, f, l, city, lic) in enumerate(agents):
            user, created = User.objects.get_or_create(username=u, defaults={"first_name": f, "last_name": l, "email": f"{u}@example.com"})
            if created:
                user.set_password("Agent@12345")
                user.save()
                AgentProfile.objects.create(user=user, phone=f"98250{10000 + i * 1111}", city=city, license_no=lic,
                                            plan="premium" if i == 0 else "standard", status="active")
                for j, d in enumerate(deals[i::3] or deals[:1]):
                    t = Transaction.objects.create(agent=user, property_title=d[0], location=d[1], client_name=d[2],
                                                   deal_type=d[3], deal_value=Decimal(d[4]), commission_rate=Decimal(d[5]),
                                                   closing_date=today - timedelta(days=12 * (j + 1)))
                    if j == 0:
                        t.authorise(User.objects.get(username="admin")); t.mark_paid()
                    elif j == 1:
                        t.authorise(User.objects.get(username="admin"))

        if not Enquiry.objects.exists():
            for n, c, y in [("Dhruv Trivedi", "Rajkot", 4), ("Meera Solanki", "Vadodara", 9), ("Faisal Memon", "Bhuj", 2)]:
                Enquiry.objects.create(name=n, phone="9876543210", email=f"{n.split()[0].lower()}@example.com", city=c,
                                       experience_years=y, message="I want to know how the 90% commission split works.")
        self.stdout.write(self.style.SUCCESS("Demo data ready. Admin: admin / Admin@12345  |  Agent: riya / Agent@12345"))
