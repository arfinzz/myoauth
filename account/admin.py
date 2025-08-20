from django.contrib import admin
from account.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class UserModelAdmin(BaseUserAdmin):
  # The fields to be used in displaying the User model.
  # These override the definitions on the base UserModelAdmin
  # that reference specific fields on auth.User.
  list_display = ('id','user_id', 'mail', 'name', 'uniqueiitdid', 'category' , 'department')
  list_filter = ('is_admin',)
  fieldsets = (
      ('User Credentials', {'fields': ('user_id', 'mail', 'password')}),
      ('Personal info', {'fields': ('name', 'uniqueiitdid' , 'category' , 'department')}),
      ('Permissions', {'fields': ('is_admin',)}),
  )
  # add_fieldsets is not a standard ModelAdmin attribute. UserModelAdmin
  # overrides get_fieldsets to use this attribute when creating a user.
  add_fieldsets = (
      (None, {
          'classes': ('wide',),
          'fields': ('user_id', 'mail', 'name', 'uniqueiitdid' , 'category' , 'department', 'password1', 'password2'),
      }),
  )
  search_fields = ('user_id',)
  ordering = ('user_id', 'mail')
  filter_horizontal = ()


# Now register the new UserModelAdmin...
admin.site.register(User, UserModelAdmin)