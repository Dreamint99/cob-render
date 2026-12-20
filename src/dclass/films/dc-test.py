import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from _helpers import *
SEQ = [
 opening("FBI · HANSSEN · 1985–2001", ref="65A-HQ-1234567"),
 title("THE TEST FILE", "Every Declassified shot kind, one after another"),
 chap("FILE 01", "The Documents", id="ch1"),
 vo("t1", "A scanned page with a redaction that peels away, a highlight, and two stamps.",
    D("zz_hanssen_affpdf@18", [[1.0,0.5,0.4],[1.3,0.5,0.42]], red=[RB([0.318,0.41,0.88,0.429],0.35)], hl=[H([0.318,0.41,0.88,0.429],0.5,0.3)],
      stamps=[ST("TOP SECRET",0.1,0.7,0.1), ST("RECEIVED",0.25,0.25,0.9,rot=6,col="blue")], tab="EXHIBIT 7", ref="FBI affidavit · Feb. 2001 · page 18", cnt=17)),
 vo("t2", "A typed memo, with one line redacted that peels later, and a word-range redaction that stays.",
    DT(["MEMORANDUM FOR THE RECORD","13 April 1953"], ["The Director has approved the project known as MKULTRA, under which research will be conducted.", "Funds are to be provided by the Technical Services Staff.", "Details of the subproject are known only to two officers of this Agency."],
       red=[RL(0,0.5), RL(2,None,[6,8])], hl=[HL(1,0.2,0.3)], stamps=[ST("SECRET",0.15,0.75,0.08)], tab="MKULTRA", cnt=18, credit="Text as quoted in the 1977 Senate hearing")),
 vo("t3", "A photo clipped into the file with a typed caption.", PR("zz_hanssen_mug", "ROBERT P. HANSSEN · FBI · 2001", tab="EXHIBIT 3", stamps=[ST("ARRESTED",0.5,0.75,0.75,rot=-12)])),
 vo("t4", "An org chart of who ran the operation, with a dashed covert link and a redacted name.",
    ORG("WHO RAN IT", [N("a","Director of Central Intelligence","Allen Dulles",0.5,0.2,0.05,dimg="zz_hanssen_mug"), N("b","Technical Services Staff","Sidney Gottlieb, chief chemist",0.5,0.5,0.25),
        N("c","Society for the Investigation of Human Ecology","CIA front foundation",0.25,0.8,0.45,red=True), N("d","Name withheld","a university researcher",0.75,0.8,0.55,redact=True,peel=0.8)],
        [["a","b"],["b","c",{"dash":True}],["b","d"]], focus="c", focusAt=0.65)),
 vo("t5", "A recon zoom on an aerial photo with a target box.", RC(dimg="zz_cia_aerial", kb=[[1,0.5,0.5],[2.2,0.55,0.45]], sensor="KH-9 HEXAGON", coords="38°57′N 77°08′W", date="08 MAR 1968", boxes=[{"r":[0.5,0.4,0.6,0.5],"at":0.5,"label":"TARGET"}])),
 vo("t6", "A recon zoom over open ocean, north of Hawaii, onto the place the submarine went down.", RC(ocean=True, ll=[-178.5,40.1], span=[60,4], coords="40°06′N 179°57′E", sensor="SOSUS · ACOUSTIC FIX", date="08 MAR 1968")),
 vo("t7", "Twenty thousand pages, found in boxes nobody had shredded.", CNT(20000, "pages of MKULTRA financial records found in 1977", unit="PAGES", srcl="Senate hearing, 1977")),
 vo("t8", "An archive drawer, where one file is pulled and stamped.", FILES(["SUBPROJECT 8","SUBPROJECT 42","SUBPROJECT 58","SUBPROJECT 68","SUBPROJECT 119"], 3, "MKULTRA · 149 SUBPROJECTS")),
 vo("t9", "And a bar chart of what it cost.", BARS("WHAT IT COST", [["Hughes Glomar Explorer",200],["Capture vehicle (the claw)",80],["Total, est.",500]], unit="$ million", src="CIA history, 2010", hi=2)),
 vo("t10", "Any shot can take a stamp overlay and the document ticker.", P("zz_hanssen_mug", fit="print", dstamp=ST("DECLASSIFIED",0.3,0.72,0.3), cnt=19)),
 end(["THE TEST FILE","Documents: test"]), brand(),
]
MUSIC = [dict(at="declass", until="brand", src="mu_drone_d", vol=0.4)]
write(__file__, "dc-test", "THE TEST FILE", SEQ, MUSIC, docs_total=142, case="HANSSEN")
