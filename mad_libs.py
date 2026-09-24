def get_user_input():
            noun = input("Enter your name: ")
            verb = input("What do you like to do in your free time?: ")
            adjective = input("Use an adjective to describe how much you looking forward to becoming a software engineer: ")
            place = input("What country are you in? ")

            while True:
                number = input("Type out your phone number in the format +234-xxx-xxx-xxx: ")
                if (len(number) == 16 and
                    number.startswith("+234-") and
                    number[8] =='-' and
                    number[12] == '-' and
                    number[5:8].isdigit() and
                    number[9:12].isdigit() and
                    number[13:16].isdigit()
                    ):
                    break
                else:
                    continue
            adjective_two = input("Use an adjective to describe how you work: ")
            return noun,verb,adjective,adjective_two,place,number

story_noun,story_verb,story_adjective,story_adjective_two,story_place,story_number = get_user_input()

story = (f"""
         Hey there!
         My name is {story_noun}.
         I like to {story_verb} during my free time.
         I am {story_adjective} looking forward to becoming a software engineer.
         I live in {story_place}.
         You can place a call anytime, my phone number is {story_number}.
         I work {story_adjective_two}.
         """
         )
print(story)




