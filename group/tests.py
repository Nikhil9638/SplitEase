from django.test import TestCase
from accounts.models import User
from decimal import Decimal
from django.urls import reverse
from .models import Expense,Group,Membership,Split
from .services import create_expense,get_group_balances

class SplitEaseTests(TestCase):
    def setUp(self):
        self.nikhil = User.objects.create_user("nikhil",password="test-pass-123")
        self.bob= User.objects.create_user("bob",password="test-pass-123")
        self.group=Group.objects.create(name="Goa")
        self.m_nikhil=Membership.objects.create(group=self.group,name="Nikhil",user=self.nikhil)
        self.m_deeti=Membership.objects.create(group=self.group,name="Deeti")
        self.m_darshil=Membership.objects.create(group=self.group,name="Darshil")
        self.everyone=[self.m_nikhil,self.m_deeti,self.m_darshil]
    def test_shares_add_up_to_the_bill(self):
        expense=create_expense(self.group,self.m_nikhil,"Tea",Decimal("100"),self.everyone)
        total=sum(split.share for split in expense.split_set.all())
        self.assertEqual(total,Decimal("100"))
    def test_stranger_cannot_open_group(self):
        self.client.force_login(self.bob)
        response=self.client.get(reverse("group_detail",args=[self.group.id]))
        self.assertEqual(response.status_code,404)
    def test_member_can_add_expense(self):
        self.client.force_login(self.nikhil)
        self.client.post(reverse("new_expense",args=[self.group.id]), {
            "description":"Tea","amount":"100",
            "paid_by":self.m_nikhil.id,"shared_by":[m.id for m in self.everyone]})
        self.assertEqual(Expense.objects.count(),1)
        self.assertEqual(Split.objects.count(),3)    
    def test_balance(self):
        expense = create_expense(self.group,self.m_nikhil,"Hotal",Decimal("3000"),self.everyone)
        balance= get_group_balances(self.group)
        total=sum(split.share for split in expense.split_set.all())        
        self.assertEqual(total,Decimal("3000"))
        self.assertEqual(
            balance,
            {
                self.m_nikhil:Decimal("2000"),
                self.m_deeti:Decimal("-1000"),
                self.m_darshil:Decimal("-1000")
            }
        )
    def test_Member_can_open(self):
        self.client.force_login(self.nikhil)
        response=self.client.get(reverse("group_detail",args=[self.group.id]))
        self.assertEqual(response.status_code,200)
    def test_member_not_login(self):
        response=self.client.get(reverse("group_detail",args=[self.group.id]))
        self.assertEqual(response.status_code,302)
    def test_stranger_cannot_Add_bill(self):
        self.client.force_login(self.bob)
        response= self.client.post(reverse("new_expense",args=[self.group.id]),{
            "description":"food",
            "amount":"3000",
            "paid_by":self.m_nikhil.id,
            "shared_by":[m.id for m in self.everyone]
        }
            )
        self.assertIn(response.status_code,[404,403])
        self.assertEqual(Expense.objects.filter(group=self.group).count(),0)        
    def test_amount_refuse(self):
        self.client.force_login(self.nikhil)
        response=self.client.post(reverse("new_expense",args=[self.group.id]),
            {
                "description":"Movie",
                "amount":"0",
                "paid_by":self.m_deeti.id,
                "shared_by":[m.id for m in self.everyone]
            }                             
        )
        self.assertEqual(response.status_code,200)
        self.assertEqual(Expense.objects.filter(group=self.group).count(),0)
    def test_stranger_notshow_list(self):
        self.client.force_login(self.bob)
        response=self.client.get(reverse("group_list"))
        self.assertEqual(response.status_code,200)
        self.assertNotContains(response,"Goa")
    def test_creator_member(self):
        self.client.force_login(self.nikhil)
        self.client.post(reverse("group_create"),{
            "name":"manali",
            "members":"deeti,nikhil",
            }
        )
        new_group = Group.objects.get(name="manali")
    
        self.assertTrue(Membership.objects.filter(group=new_group ,user=self.nikhil).exists())
        
        
        def test_api_needs_login(self):
            response = self.client.get("/api/groups/")
            self.assertEqual(response.status_code, 401)
        
        
        
        
        
        

        
        
        