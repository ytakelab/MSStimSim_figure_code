#include <iostream>
#include <time.h>
#include <vector>
using namespace std;

int N = 1335; // total cells (vertex)  (id 0-1334)

// dist[x][y] に頂点xから頂点yへの最短距離が入るように計算する
// 初期値の大きい値の設定に注意
vector<vector<int>> dist(N, vector<int>(N, 100000000));




int randint(int min_num, int max_num) {
    return rand() % (max_num - min_num + 1) + min_num;
}





void add_edge(int start_id_source, int end_id_source, int start_id_target, int end_id_target, int n_proj) {
    //In each random projection, add each edges into Graph.
    
    for (int source = start_id_source; source <= end_id_source; source++) {
        
        for (int i = 0; i < n_proj; i++) {
            int target = randint(start_id_target, end_id_target);
            
            if (source == target){
                continue;
            }

            // 今回は重みなし(コスト1)の(単純化された)有向グラフ
            int cost = 1;
            dist.at(source).at(target) = cost;
        }    
    }
}
            
            
            

int main(void){
    
    srand((unsigned int)time(NULL)); // 乱数の種を初期化（プログラムの先頭で1回のみ）
    
    // Calculate average shortest path length as a simplified directed graph. (not have weight on edge) 
    
    // start and end cell id of each celltypes
    int hpc_pyr_s = 0;    // start cell id
    int hpc_pyr_e = 799;  // end cell id
    int hpc_bas_s = 800;
    int hpc_bas_e = 999;
    int hpc_olm_s = 1000;
    int hpc_olm_e = 1199;
    
    int ms_gaba_s = 1200;
    int ms_gaba_e = 1214;
    int ms_ach_s = 1215;
    int ms_ach_e = 1249;
    int ms_glu_s = 1250;
    int ms_glu_e = 1304;
    
    int ls_gaba_s = 1305;
    int ls_gaba_e = 1334;
    
    
    
    // numbers of projections
    int input_pyr_pyr = 25;
    int input_pyr_bas = 100;
    int input_pyr_olm = 10;
    int input_pyr_ls = 1;
    
    int input_bas_pyr = 50;
    int input_bas_bas = 60;
    
    int input_olm_pyr = 20;
    
    int input_gaba_ach = 10;
    int input_gaba_glu = 10;
    int input_gaba_olm = 174;
    int input_gaba_bas = 174;
    
    int input_ach_gaba = 10;
    int input_ach_glu = 10;
    int input_ach_olm = 31;
    int input_ach_bas = 31;
    int input_ach_pyr = 171;
    
    int input_glu_gaba = 10;
    int input_glu_ach = 10;
    int input_glu_olm = 54;
    int input_glu_bas = 54;
    int input_glu_pyr = 18;
    
    int input_ls_gaba = 10;
    int input_ls_ach = 10;







    // connections from pyramidal to pyramidal
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr);
    
    // connections from pyramidal to basket
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas);
    
    // connections from pyramidal to OLM
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm);
    
    // connections from basket to pyramidal
    add_edge(hpc_bas_s, hpc_bas_e, hpc_pyr_s, hpc_pyr_e, input_bas_pyr);
    
    // connections from basket to basket
    add_edge(hpc_bas_s, hpc_bas_e, hpc_bas_s, hpc_bas_e, input_bas_bas);
    
    // connections from OLM to pyramidal
    add_edge(hpc_olm_s, hpc_olm_e, hpc_pyr_s, hpc_pyr_e, input_olm_pyr);
    
    
    
    // connections from GABA to Ach
    add_edge(ms_gaba_s, ms_gaba_e, ms_ach_s, ms_ach_e, input_gaba_ach);
    
    // connections from GABA to Glu
    add_edge(ms_gaba_s, ms_gaba_e, ms_glu_s, ms_glu_e, input_gaba_glu);
    
    // connections from Ach to GABA
    add_edge(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba);
    
    // connections from Ach to Glu
    add_edge(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu);
    
    // connections from Glu to GABA
    add_edge(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba);
    
    // connections from Glu to Ach
    add_edge(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach);
    
    
    
    // connections from Ach to OLM
    add_edge(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm);
    
    // connections from Ach to BAS
    add_edge(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas);
    
    // connections from Ach to PYR
    add_edge(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr);
    
    // connections from GABA to OLM
    add_edge(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm);
    
    // connections from GABA to BAS
    add_edge(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas);
    
    // connections from Glu to OLM
    add_edge(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm);
    
    // connections from Glu to BAS
    add_edge(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas);
    
    // connections from Glu to PYR
    add_edge(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr);
    
    
    
    // connections from pyramidal to LS
    add_edge(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls);
    
    
    
    // connections from LS to GABA
    add_edge(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba);
    
    // connections from LS to Ach
    add_edge(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach);
    
    
    // 同じ頂点同士の距離は0
    for (int i = 0; i < N; i++) {
        dist[i][i] = 0;
    }


	
	
	
	
	
	
	
	
	
	
	
	
	time_t start_time = time(NULL); // 開始時間

    // すべての頂点同士について最短経路を計算する(ワーシャルフロイド法) (xがfrom, yがto, kがvia)
    for (int k = 0; k < N; k++) {
        for (int x = 0; x < N; x ++) {
            for (int y = 0; y < N; y++) {
                
                dist.at(x).at(y) = min(dist.at(x).at(y), dist.at(x).at(k) + dist.at(k).at(y));
                
            }
        }
        // progress print
        cout << k << endl;
    }
	
	time_t end_time = time(NULL); // 終了時間
	
	
	// ワーシャルフロイドの計算にかかった時間
	int calc_time = end_time - start_time;  // sec
	int calc_min = calc_time / 60;
	int calc_sec = calc_time % 60;
	cout << calc_min << "min" << calc_sec << "sec" << endl;
	
        
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	double sum_SPL = 0;  // sum of shortest path length

	// 各(始点, 終点)のパターンにおける最短経路長を合計していく
	for (int row = 0; row < N; row++) {
		for (int col = 0; col < N; col++) {

			if (row == col) {  // 始点と終点が等しいものは除外する
	            continue;
			}

			sum_SPL += dist.at(row).at(col);
		}
	}

	
	// 平均最短経路長
	double div = N * N - N;
	
	cout << sum_SPL / div << endl;



}








