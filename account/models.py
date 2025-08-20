from django.db import models
from django.contrib.auth.models import BaseUserManager,AbstractBaseUser

#  Custom User Manager
class UserManager(BaseUserManager):
  def create_user(self, user_id, password=None, password2=None):
      """
      Creates and saves a User with the given email, name, tc and password.
      """
      if not user_id:
          raise ValueError('User must have an user_id address')

      user = self.model(
          user_id=user_id,
      )

      user.set_password(password)
      user.save(using=self._db)
      return user

  def create_superuser(self, user_id, password=None):
      """
      Creates and saves a superuser with the given email, name, tc and password.
      """
      user = self.create_user(
          user_id=user_id,
          password=password,
          
      )
      user.is_admin = True
      user.save(using=self._db)
      return user

#  Custom User Model user_id, mail, name, uniqueiitdid, category, department
class User(AbstractBaseUser):
  user_id = models.CharField(
      max_length=255,
      unique=True,
  )
  name = models.CharField(max_length=200, null=True)
  mail = models.CharField(max_length=200, null=True)
  uniqueiitdid = models.CharField(max_length=200, null=True)
  category = models.CharField(max_length=200, null=True)
  department = models.CharField(max_length=200, null=True)
  is_active = models.BooleanField(default=True)
  is_admin = models.BooleanField(default=False)
  
  

  objects = UserManager()

  USERNAME_FIELD = 'user_id'
  REQUIRED_FIELDS = []

  def __str__(self):
      return self.user_id

  def has_perm(self, perm, obj=None):
      "Does the user have a specific permission?"
      # Simplest possible answer: Yes, always
      return self.is_admin

  def has_module_perms(self, app_label):
      "Does the user have permissions to view the app `app_label`?"
      # Simplest possible answer: Yes, always
      return True

  @property
  def is_staff(self):
      "Is the user a member of staff?"
      # Simplest possible answer: All admins are staff
      return self.is_admin




