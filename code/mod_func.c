#include <stdio.h>
#include "hocdec.h"
#define IMPORT extern __declspec(dllimport)
IMPORT int nrnmpi_myid, nrn_nobanner_;

extern void _CA1ih_reg();
extern void _CA1ika_reg();
extern void _CA1ikdr_reg();
extern void _CA1ina_reg();
extern void _Ih_reg();
extern void _MyExp2SynBB_reg();
extern void _MyExp2SynNMDA_reg();
extern void _MyExp2SynNMDABB_reg();
extern void _SAC2RGCexc_reg();
extern void _SAC2RGCexc2_reg();
extern void _caolmw_reg();
extern void _gap_reg();
extern void _icaolmw_reg();
extern void _iholmw_reg();
extern void _kcaolmw_reg();
extern void _kdrbwb_reg();
extern void _nafbwb_reg();
extern void _revgap_reg();

void modl_reg(){
	//nrn_mswindll_stdio(stdin, stdout, stderr);
    if (!nrn_nobanner_) if (nrnmpi_myid < 1) {
	fprintf(stderr, "Additional mechanisms from files\n");

fprintf(stderr," CA1ih.mod");
fprintf(stderr," CA1ika.mod");
fprintf(stderr," CA1ikdr.mod");
fprintf(stderr," CA1ina.mod");
fprintf(stderr," Ih.mod");
fprintf(stderr," MyExp2SynBB.mod");
fprintf(stderr," MyExp2SynNMDA.mod");
fprintf(stderr," MyExp2SynNMDABB.mod");
fprintf(stderr," SAC2RGCexc.mod");
fprintf(stderr," SAC2RGCexc2.mod");
fprintf(stderr," caolmw.mod");
fprintf(stderr," gap.mod");
fprintf(stderr," icaolmw.mod");
fprintf(stderr," iholmw.mod");
fprintf(stderr," kcaolmw.mod");
fprintf(stderr," kdrbwb.mod");
fprintf(stderr," nafbwb.mod");
fprintf(stderr," revgap.mod");
fprintf(stderr, "\n");
    }
_CA1ih_reg();
_CA1ika_reg();
_CA1ikdr_reg();
_CA1ina_reg();
_Ih_reg();
_MyExp2SynBB_reg();
_MyExp2SynNMDA_reg();
_MyExp2SynNMDABB_reg();
_SAC2RGCexc_reg();
_SAC2RGCexc2_reg();
_caolmw_reg();
_gap_reg();
_icaolmw_reg();
_iholmw_reg();
_kcaolmw_reg();
_kdrbwb_reg();
_nafbwb_reg();
_revgap_reg();
}
