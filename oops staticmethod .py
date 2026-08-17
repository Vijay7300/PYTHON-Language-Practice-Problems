class st:
    def instance(self):
        print("this is the instance method")

    @staticmethod     # used for specific task, this and below method
    def stic():
        print("this is the static method")

    @classmethod     # access only class attr
    def cl(cls):
        print("this is the class method")

obj=st()       # creating obj.
obj.instance()     # we can't direct call instance method without obj.

obj.stic()    # may be direct call without obj.
obj.cl()         # may be direct call without obj.