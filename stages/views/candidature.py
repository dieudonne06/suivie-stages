<<<<<<< HEAD
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from ..forms import CandidatureForm, StatutCandidatureForm
from ..models import Candidature, Etudiant, Offre


@login_required
@permission_required("stages.add_candidature", raise_exception=True)
def candidater(request: HttpRequest, offre_id: int) -> HttpResponse:
    etudiant = get_object_or_404(Etudiant, user=request.user)
    offre = get_object_or_404(Offre, pk=offre_id)

=======

from django.http import HttpRequest, HttpResponse

from stages.models.offre import Offre
from stages.models.etudiant import Etudiant
from stages.models.candidature import Candidature
from django.shortcuts import render, get_object_or_404, redirect
from stages.forms import CandidatureForm,ChangeCandidatureStatusForm
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required("stages.add_candidature",raise_exception=True)
def candidater_offre(request:HttpRequest, offre_id:int)->HttpResponse:
    offre = get_object_or_404(Offre, id=offre_id)
    etudiant = get_object_or_404(Etudiant, user = request.user)
>>>>>>> c1164c90fa564d806e2ffc42ffb454e9fe36b3d3
    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.offre = offre
            candidature.etudiant = etudiant
            candidature.save()
<<<<<<< HEAD

            return redirect("stages:detail_offre", offre.pk)

    else:
        form = CandidatureForm()

    return render(
        request,
        "stages/candidature.html",
        {"offre": offre, "etudiant": etudiant, "form": form},
    )


@login_required
@permission_required("stages.change_candidature", raise_exception=True)
def changer_statut_candidature(
    request: HttpRequest,
    candidature_id: int,
) -> HttpResponse:
    user = request.user
    candidature = get_object_or_404(
        Candidature,
        pk=candidature_id,
        offre__entreprise__tuteurs__user=user,
    )

    if request.method != "POST":
        return redirect("stages:detail_offre", candidature.offre_id)

    form = StatutCandidatureForm(request.POST, instance=candidature)

    if form.is_valid():
        form.save()

    return redirect("stages:detail_offre", candidature.offre_id)
=======
            return redirect("stages:detail_candidature", candidature.id)
    else:
        form = CandidatureForm()
    return render(request, "stages/candidater_offre.html", {"offre": offre, "etudiant": etudiant, "form": form})


def detail_candidature(request:HttpRequest, candidature_id:int)->HttpResponse:
    candidature = get_object_or_404(Candidature, id=candidature_id)
    return render(
        request, 
        "stages/detail_candidature.html", 
        {
            "candidature": candidature
        }
    )

@login_required
@permission_required("stages.change_candidature", raise_exception=True)
def changer_status(request:HttpRequest, candidature_id:int)->HttpResponse:
    user = request.user
    candidature = get_object_or_404(Candidature, id=candidature_id, offre__entreprise__tuteur_entreprises__user=user) #une offre à une entreprise, une entreprise à des tuteurs, un tuteur à des users
    if request.method == "POST":
        form = ChangeCandidatureStatusForm(request.POST)
        if form.is_valid():
            candidature.statut = form.cleaned_data["statut"]
            candidature.save()
            return redirect("stages:details_offre",candidature.offre_id)
    else:
        form = ChangeCandidatureStatusForm()
    return render(
        request,
        "stages/details_offre.html",
        candidature.offre_id
    )
>>>>>>> c1164c90fa564d806e2ffc42ffb454e9fe36b3d3
