from django.shortcuts import render
import math

def home(request):
    context = {}

    if request.method == "POST":
        total = int(request.POST.get("total"))
        attended = int(request.POST.get("attended"))

        if total > 0 and attended <= total:
            percentage = (attended / total) * 100
            context["percentage"] = round(percentage, 2)

            required = 75

            if percentage >= required:
                context["eligible"] = True

                # How many classes can be missed
                max_total = attended / 0.75
                can_miss = math.floor(max_total - total)
                context["can_miss"] = max(can_miss, 0)

            else:
                context["eligible"] = False

                needed = math.ceil(
                    (0.75 * total - attended) / (1 - 0.75)
                )
                context["needed"] = max(needed, 0)

    return render(request, "home.html", context)