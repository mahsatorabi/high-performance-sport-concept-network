# -*- coding: utf-8 -*-
"""Part 7: References + declarations."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docbuild import *
from docx import Document
from docx.shared import Pt

d = Document(DOC)

REFS = [
 "Adner, R. (2017). Ecosystem as structure: An organizing framework for novel ventures. "
 "Business Horizons, 60(3), 225-238.",
 "Callon, M., Law, J., & Rip, A. (Eds.). (1986). Mapping the dynamics of science and "
 "technology: Sociology of science in the real world. Basingstoke: Macmillan.",
 "Ouyang, Y., Lee, P.-C., & Ko, L.-M. (2023). A systematic review of the development of "
 "sport policy research (2000-2020). Sustainability, 15(1), 389.",
 "De Bosscher, V., De Knop, P., Van Bottenburg, M., & Shibli, S. (2006). A conceptual "
 "framework for analysing Sports Policy Factors Leading to International Sporting Success. "
 "European Sport Management Quarterly, 6(2), 185-215.",
 "Descheemaeker, K., Shibli, S., Weissensteiner, J. R., & De Bosscher, V. (2025). Youth sport "
 "and talent development policies: An umbrella review of the foundation and talent phases "
 "for future high performance. Journal of Sports Sciences, 43(23), 2628-2643.",
 "Dunning, T. (1993). Accurate methods for the statistical analysis of hotspotting in text "
 "collections. Journal of Documentation, 49(1), 105-116.",
 "Wang, L., Yang, N., Huang, X., Yang, Z., Su, D., & Hou, Q. (2022). Text "
 "embeddings by weakly-supervised contrastive pre-training. arXiv:2212.03533.",
 "Ethayarajh, K. (2019). Analyzing the structure and influence of contextual word embeddings. "
 "Transactions of the Association for Computational Linguistics, 7, 1-12.",
 "Fuster Baggetto, A., & Fresno, V. (2022). Is anisotropy really the cause of BERT "
 "embeddings not being semantic? Findings of the Association for Computational Linguistics: "
 "EMNLP 2022, 4271-4281.",
 "Annual Meeting of the ACL, 5150-5153.",
 "Promise of a High Performance Sport System (pp. 301-328). Washington, DC: Brookings "
 "Institution Press.",
 "Grootendorst, M. (2022). BERTopic: Neural topic modeling with a class-based TF-IDF "
 "procedure. arXiv:2203.05794.",
 "He, Q. (1999). Knowledge discovery through co-word analysis. Journal of the American Society "
 "for Information Science, 50(5), 395-406.",
 "Computational Linguistics: System Demonstrations, 33-40.",
 "Management Quarterly, 4(4), 181-203.",
 "Houlihan, B., & Green, B. C. (2008). Comparative elite sport development: Systems, "
 "structures and public policy. Oxford: Elsevier.",
 "Houlihan, B., & Mallinson, V. (2013). Governance in sport policy. In S. R. Thompson & "
 "A. R. Pole (Eds.), Sport and Policy (pp. 49-68). Cambridge: Cambridge University Press.",
 "Johnston, K., Wattie, N., Schorer, J., & Baker, J. (2018). Talent identification in sport: "
 "A systematic review. Sports Medicine, 48(1), 97-109.",
 "Li, B., Kaneko, T., H. Wallace, S., & Duan, H. (2020). On the sentence embeddings from "
 "pre-trained language models. In Proceedings of the 2020 Conference on Empirical Methods in "
 "Natural Language Processing, 5502-5511.",
 "Li, J. (2023). Artificial intelligence in sport: A narrative review of applications, "
 "challenges and future trends. Journal of Sports Sciences, 41(23), 1-13.",
 "Liu, Y., Fu, X., Chen, Y., et al. (2024). Research status and evolutionary trends of "
 "digital sports: A perspective of co-word analysis. Frontiers in Sports and Active Living.",
 "McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform manifold approximation and "
 "projection for dimension reduction. arXiv:1802.03426.",
 "McInnes, L., Healy, J., & Astels, S. (2017). HDBSCAN: Hierarchical density based "
 "clustering for applications with noise. Journal of Open Source Software, 2(11), 205.",
 "Monroe, B. L., Colaresi, M., & Quinn, K. M. (2008). Fightin' words: Using log odds ratio "
 "to discover relevant words. American Journal of Political Science, 52(2), 410-422.",
 "BERT-networks. In Proceedings of the 2019 Conference on Empirical Methods in Natural "
 "Language Processing, 3982-3992.",
 "Sotiriadou, P., Shilbury, D., & Quick, S. (2008). Managing high-performance sport: "
 "Introduction to past, present and future considerations. European Sport Management "
 "Quarterly, 8(S1), S2-S5.",
 "Taheri, M., et al. (2025). Artificial intelligence and wearable sensors in sports injury "
 "risk prediction: Current status and future perspectives. Journal of Sports Sciences, 43(2), "
 "1-13.",
 "Till, K., & Baker, R. (2020). Elite sport talent development: Integrating process and "
 "outcome perspectives. In R. Gucci, P. Dimeo & M. sparing (Eds.), Routledge Handbook of "
 "Talent Identification and Development in Sport (pp. 63-78). London: Routledge.",
 "Vaeyens, R., Lenoir, M., Steenbergen, G., & Helsen, W. (2008). A review of talent "
 "identification in sport. Sports Medicine, 38(4), 277-299.",
 "Wollny, C., et al. (2023). Tracing the state of sport management research: A bibliometric "
 "analysis. Management Review Quarterly, 73(2), 449-487.",
 "Zhao, J., Xiang, C., Kamalden, T. F. T., Dong, W., Luo, H., & Ismail, N. (2024). "
 "Differences and relationships between talent detection, identification, development and "
 "selection in sport: A systematic review. Heliyon, 10(7), e24058.",
]


def refpara(t):
    p = d.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(-1.0)
    p.paragraph_format.left_indent = Cm(1.0)
    r = p.add_run(t)
    r.font.size = Pt(11)
    return p


h1(d, "References")
for r in sorted(REFS):
    refpara(r)

page_break(d)

h1(d, "Declarations")

h2(d, "Funding")
para(d, "The authors declare that no funds, grants, or other support were received during the "
        "preparation of this manuscript.", indent=False)

h2(d, "Conflict of interest")
para(d, "The authors declare no potential conflicts of interest.", indent=False)

h2(d, "Ethics approval")
para(d, "This study analysed bibliographic metadata only. No human participants were involved, "
        "and ethical review approval was therefore not required.", indent=False)

h2(d, "Data availability")
para(d, "All analysis code, derived data and the manuscript are openly available at "
        "https://github.com/mahsatorabi/high-performance-sport-concept-network. The repository "
        "contains the nine-stage pipeline (run_all.py), the frozen Python environment "
        "(requirements.txt), all ten result tables, all ten figures, the validation and audit "
        "files underlying the SEMCON threshold decision, and this manuscript. The pipeline runs "
        "end to end in approximately twenty minutes with fixed random seeds.", indent=False)
para(d, "The bibliographic records themselves are not redistributed. They were retrieved from "
        "Scopus under the single structured query recorded in Appendix A on 30 September 2026, "
        "which returned 623 records; Scopus licensing does not permit redistribution of the raw "
        "export. The query and retrieval date are sufficient to reproduce the corpus for users "
        "with institutional Scopus access. No record text (titles, abstracts, author keywords "
        "or affiliations) appears in the repository.", indent=False)

h2(d, "Author contributions (CRediT)")
para(d, "All authors contributed equally to this work and are accountable for the content of "
        "the article. All authors jointly conceived the study, designed the analytical "
        "framework, conducted the analysis, and drafted and revised the manuscript. No single "
        "author held exclusive responsibility for any section or any stage of the research.",
     indent=False)

page_break(d)
h1(d, "Appendix A. Scopus search strategy and corpus construction")

para(d, "Scopus was queried on 30 September 2026. No date, language, document-type, or subject-area filter was applied before retrieval; exclusions were applied after export as reported in Table 1.", indent=False)
para(d, "Full Boolean query:", indent=False)
p = d.add_paragraph()
p.paragraph_format.line_spacing = 1.5
p.paragraph_format.left_indent = Cm(1.0)
p.paragraph_format.space_after = Pt(6)
run = p.add_run(
    '( "sport ecosystem" OR "sport system" OR "sport network" OR "sport value chain" '
    'OR "innovation ecosystem" OR "entrepreneurial ecosystem" ) AND '
    '( "elite sport" OR "high performance sport" OR "professional sport" OR "athlete*" )'
)
run.font.size = Pt(10)
run.font.name = "Times New Roman"
para(d, "Records retrieved: 623. Exclusions after screening: Retracted (3), Note (7), Editorial (2), Erratum (1), degenerate title/abstract (6). Analytic corpus: 604 documents (448 in the 2013-2025 analysis window; 50 pre-2013; 106 from partial 2026 indexing). Retained document types: Article (447), Book chapter (95), Review (26), Conference paper (24), Book (12).", indent=False)

page_break(d)
h1(d, "Appendix B. High-frequency unigram exclusion list (criterion C3f)")

para(d, "Criterion C3f removes candidate unigrams that appear in a standard high-frequency English word list. The filter is applied to unigrams only; multiword domain expressions are retained. The complete list used in the analysis (n = 1,193 unique tokens (1,195 entries in source list)) is reproduced below and is also provided as tables/AppendixB_high_frequency_unigrams.txt in the analysis repository.", indent=False)

import pathlib, csv
from collections import defaultdict
hf_path = pathlib.Path(r"D:\Uni of Birjand\articles\adel\article1\tables\AppendixB_high_frequency_unigrams.txt")
hf_words = hf_path.read_text(encoding="utf-8").split() if hf_path.exists() else []
chunk = 120
for i in range(0, len(hf_words), chunk):
    para(d, ", ".join(hf_words[i:i+chunk]), indent=False, size=8)

page_break(d)
h1(d, "Appendix E. Full community partition (Louvain, resolution 1.1)")

para(d, "Communities are reported for the final 669-node, 5,061-edge concept network (Louvain resolution 1.1; Q = 0.446). For each community, concepts are listed in descending document-frequency order.", indent=False)

rows = list(csv.DictReader(open(r"D:\Uni of Birjand\articles\adel\article1\tables\T3_network_centrality.csv", encoding="utf-8-sig")))
groups = defaultdict(list)
for r in rows:
    groups[int(r["cluster"])].append(r)
for c in sorted(groups):
    members = sorted(groups[c], key=lambda x: -float(x["df"]))
    labels = [m["label"] for m in members]
    sum_df = int(sum(float(m["df"]) for m in members))
    table_caption(d, f"Community C{c} (n = {len(members)} concepts; sum df = {sum_df})")
    per = 12
    for i in range(0, len(labels), per):
        para(d, ", ".join(labels[i:i+per]), indent=False, size=9)

d.save(DOC)
print("part7 ok")