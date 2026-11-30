from django.shortcuts import render
from rdkit import Chem
from rdkit.Chem import AllChem
import py3Dmol


def show_3d(smiles, name="molecule"):
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    AllChem.EmbedMolecule(mol)
    AllChem.UFFOptimizeMolecule(mol)
    block = Chem.MolToMolBlock(mol)
    view = py3Dmol.view(width=500, height=500)
    view.addModel(block, "mol")
    view.setStyle({"stick": {}})
    view.zoomTo()
    html = view._make_html()
    with open(f"templates/{name}.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Zapisano: {name}.html")


def Strona(request):
    smiles = ""
    if request.method == "POST":
        smiles = request.POST["smiles"]
        show_3d(smiles)
    return render(request, "strona1.html")


def molecule(request):
    return render(request, "molecule.html")