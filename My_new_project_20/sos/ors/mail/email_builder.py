class EmailBuilder:
    @staticmethod

    def sign_up(obj):
        msg=""
        msg += "welcome to ORS!\n"
        msg += "your registration was successfully.\n\n"
        msg += f"Login ID: {obj.login_id}\n"
        msg += f"Password: {obj.password}\n"
        msg += "log in at : https://www.raysedtech.com/\n"
        msg += "please change your password after first login  for  security.\n"
        return msg

    @staticmethod
    def change_password(params):
        msg = ""
        msg += "Password Changed Successfully\n"
        msg += f"Hi {params['firstName']} {params['lastName']}, your password has been updated.\n\n"
        msg += f"Login ID: {params['loginId']}\n"
        msg += f"New Password: {params['password']}\n"
        return msg

    @staticmethod
    def forgot_password(params):
        msg = ""
        msg += "Password Recovery\n"
        msg += f"Hi {params['firstName']} {params['lastName']}, here are your login details:\n\n"
        msg += f"Login ID: {params['loginId']}\n"
        msg += f"Password: {params['password']}\n\n"
        msg += "Thank you for using ORS."
        return msg
