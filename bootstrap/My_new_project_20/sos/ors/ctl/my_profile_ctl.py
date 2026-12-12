from django.shortcuts import render

from .base_ctl import BaseCtl
from ..service.user_service import UserService


class MyProfileCtl(BaseCtl):

    def display(self,  request, params={}):
        id = request.session['id']
        user = self.get_service().get(id)
        self.form['user'] = user
        self.form['first_name'] = user.first_name
        self.form['last_name'] = user.last_name
        self.form['login_id'] = user.login_id
        self.form['address'] = user.address
        self.form['dob'] = user.dob
        self.form['gender'] = user.gender

        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request, params={}):

        return render(request, self.get_template(), {'form': self.form})

    def get_template(self):
        return 'my_profile.html'

    def get_service(self):
          return UserService()



