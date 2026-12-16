from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from stages.forms import OffreForm
from stages.models.offre import Offre
from stages.models.entreprise import Entreprise
from stages.models.competence import Competence
from django.contrib.auth.decorators import login_required, permission_required

def liste_offres(request):
    offres = (Offre.objects.prefetch_related("competences").select_related("entreprise"))
    # for offre in offres:
    #     for competence in offre.competences.all():
    #         print(competence.libelle)
    return render(
        request,
        "stages/listes_offres.html",
        {"offres":offres}
    )

def details_offre(request,id):
    offre = get_object_or_404(
        Offre.objects.prefetch_related(
            "candidatures",
            "entreprise",
            "competences",
            "candidatures__etudiant"
        ), 
        id=id
    )
    print(offre)
    return render(
        request,
        "stages/details_offre.html",
        {"offre":offre}
    )
@login_required
@permission_required("stages.add_offre", raise_exception=True)
def publier_offre(request: HttpRequest)->HttpResponse:
    entreprise = get_object_or_404(Entreprise, tuteur_entreprises__user=request.user,)
    if request.method == "POST":
        form = OffreForm(request.POST)
        if form.is_valid():
            offre = form.save(commit=False)
            offre.entreprise = entreprise
            offre.save()
            form.save_m2m()
            return redirect("stages:details_offre", offre.id)
    else:
        form = OffreForm()
    return render(request, "stages/publier_offre.html", {"entreprise": entreprise, "form": form})

