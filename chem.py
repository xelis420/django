from rdkit import Chem
from rdkit.Chem import AllChem
import py3Dmol


def show_3d(smiles, name="molecules"):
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
    with open(f'{name}.html', 'w', encoding="utf-8") as f:
        f.write(html)
    print(f"Zapisano: {name}.html")

show_3d("CCO", "etanol")
show_3d("C1=CC2=C(C=C1O)C(=CN2)CCN", "serotonina")
show_3d("CC(=O)Nc1ccc(O)cc1", "paracetamol")
show_3d("O", "woda")
show_3d("CN1CCC[C@H]1c2cccnc2", "nikotyna")
show_3d("CC1=C2C(CCC3(C2CCC1(C3(C(=O)OC)O)OC(=O)C4=CC=CC=C4)O)C5C(C(C(C(O5)(C)C(=O)OC)OC(=O)C6=CC=CC=C6)OC(=O)C7=CC=CC=C7)OC(=O)C8=CC=CC=C8", "paclitaxel")
