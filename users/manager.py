from django.contrib.auth.models import BaseUserManager


class UserManger(BaseUserManager):
    def create_user(self, phone, username, email, password):
        if not phone:
            raise ValueError('You must have phone number!')
        if not username:
            raise ValueError('You must have username!')
        if not email:
            raise ValueError('you must have email!')
        if not password:
            raise ValueError('You must have password!')

        user = self.model(phone=phone, username=username, email=self.normalize_email(email))
        user.set_password(password)
        user.save(using=self.db)

        return user

    def create_super_user(self, phone, username, email, password):
        user = self.create_user(phone, username, email, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self.db)

        return user



