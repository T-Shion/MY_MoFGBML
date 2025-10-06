package cilabo.fuzzy.knowledge.factory;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

import cilabo.fuzzy.knowledge.FuzzyTermTypeForMixed;
import cilabo.fuzzy.knowledge.Knowledge;
import cilabo.fuzzy.knowledge.membershipParams.Parameters;
import cilabo.main.ExperienceParameter.DIVISION_TYPE;
import jfml.membershipfunction.PointSetShapeType;
import jfml.membershipfunction.PointType;
import jfml.term.FuzzyTermType;

/**
 * 三角形型のファジィ集合によるKnowledgeBaseを生成する．
 * @author Takigawa Hiroki
 *
 */
public class HomoTriangleKnowledgeFactory{

	/** Number of features */
	int dimension;

	/** Parameters of membership functions */
	Parameters parameters;

	/**
	 * インスタンスを生成
	 * @param parameters 分割区間のパラメータ
	 */
	public HomoTriangleKnowledgeFactory(Parameters parameters) {
		if(Objects.isNull(parameters)) {
			throw new IllegalArgumentException("argument [parameters] is null @HomoTriangleKnowledgeFactory.HomoTriangleKnowledgeFactory");
		}
		this.parameters = parameters;
		this.dimension = parameters.getNumberOfDimension();
	}

	/**
	 * 入力された分割数の三角形型のファジィ集合から構成されるKnowledgeBaseを生成
	 * @param K 分割数配列:[次元][分割数]
	 */
	public void create(int[][] K) {

		// make fuzzy sets
		FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
		int shapeType = FuzzyTermType.TYPE_triangularShape;
		for(int dim_i = 0; dim_i < dimension; dim_i++) {
			int len=0; for(int k_i: K[dim_i]) {len += k_i;}
			fuzzySets[dim_i] = new FuzzyTermTypeForMixed[len + 1];

			//Don't care を追加
			fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();

			for(int j=1, cnt=1; j < K[dim_i].length + 1; j++) {
				float[][] param = parameters.triangle(DIVISION_TYPE.equalDivision, dim_i, K[dim_i][j-1]);
				for(int k_i=0; k_i<K[dim_i][j-1]; k_i++) {
					String name = Knowledge.makeFuzzyTermName(DIVISION_TYPE.equalDivision, shapeType, cnt);
					fuzzySets[dim_i][cnt] = new FuzzyTermTypeForMixed(name, shapeType, param[k_i], DIVISION_TYPE.equalDivision, K[dim_i][j-1], k_i);
					cnt++;
				}
			}
		}

		// Create
		Knowledge knowledge = Knowledge.getInstance();
		knowledge.setFuzzySets(fuzzySets);

		return;
	}
	
	/**
	 * 指定された属性を台形状、他を三角形型のファジィ集合から構成されるKnowledgeBaseを生成
	 * @param trapezoidDimension 台形状にする属性のインデックス
	 * @param trapezoidParams 台形状の個別パラメータ [K][4]配列
	 * @param trapezoidK 台形状の分割数
	 * @param triangleK 三角形状の分割数
	 */
	public void createCustomTrapezoidTriangle(int trapezoidDimension, float[][] trapezoidParams, 
	                                        int trapezoidK, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        // 指定された属性は台形状、他は三角形型
	        int shapeType = (dim_i == trapezoidDimension) ? 
	            FuzzyTermType.TYPE_trapezoidShape : FuzzyTermType.TYPE_triangularShape;
	        
	        // 分割数の設定
	        int K = (dim_i == trapezoidDimension) ? trapezoidK : triangleK;
	        
	        fuzzySets[dim_i] = new FuzzyTermTypeForMixed[K + 1];

	        //Don't care を追加
	        fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();

	        // パラメータ生成
	        float[][] param;
	        if(dim_i == trapezoidDimension) {
	            param = parameters.individualTrapezoid(DIVISION_TYPE.equalDivision, dim_i, K, trapezoidParams);
	        } else {
	            param = parameters.triangle(DIVISION_TYPE.equalDivision, dim_i, K);
	        }
	        
	        for(int k_i = 0; k_i < K; k_i++) {
	            String name = Knowledge.makeFuzzyTermName(DIVISION_TYPE.equalDivision, shapeType, k_i + 1);
	            fuzzySets[dim_i][k_i + 1] = new FuzzyTermTypeForMixed(name, shapeType, param[k_i], DIVISION_TYPE.equalDivision, K, k_i);
	        }
	    }

	    // Create
	    Knowledge knowledge = Knowledge.getInstance();
	    knowledge.setFuzzySets(fuzzySets);

	    return;
	}


	/** 2-5分割分割三角形型ファジィのKBを生成 */
	public void create2_3_4_5() {
		int[][] tmp = new int[this.dimension][];
		for(int i=0; i<this.dimension; i++) {
			//tmp[i] = new int[]{2,3,4,5};
			tmp[i] = new int[] {5};
		}
		this.create(tmp);
		return;
	}

	/**
	 * 特定の属性に台形状とその補集合、他を三角形状から構成されるKnowledgeBaseを生成
	 * @param mixedDimension 台形状とその補集合にする属性のインデックス
	 * @param trapezoidParams 台形状のパラメータ [4]配列 [a, b, c, d]
	 * @param triangleK 三角形状の分割数
	 */
	public void createTrapezoidComplementTriangle(int mixedDimension, float[] trapezoidParams, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == mixedDimension) {
	            // 2つの台形状（2分割）
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[3]; // Don't care + 2分割
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
            // 1番目のファジィ集合：台形状
            String firstTrapezoidName = Knowledge.makeFuzzyTermName(DIVISION_TYPE.equalDivision, FuzzyTermType.TYPE_trapezoidShape, 1);
            fuzzySets[dim_i][1] = new FuzzyTermTypeForMixed(
                firstTrapezoidName, FuzzyTermType.TYPE_trapezoidShape, trapezoidParams, 
                DIVISION_TYPE.equalDivision, 2, 0);
	            
            // 2番目のファジィ集合：1つ目の台形状の補集合
            String complementName = Knowledge.makeFuzzyTermName(DIVISION_TYPE.equalDivision, FuzzyTermType.TYPE_trapezoidShape, 1);
            FuzzyTermTypeForMixed complementFuzzyTerm = new FuzzyTermTypeForMixed(
                complementName, FuzzyTermType.TYPE_trapezoidShape, trapezoidParams, 
                DIVISION_TYPE.equalDivision, 2, 1);
            
            // 補集合に設定
            complementFuzzyTerm.setComplement("true");
            
            fuzzySets[dim_i][2] = complementFuzzyTerm;
	            
	        } else {
	            // 三角形状（5分割）
	            int shapeType = FuzzyTermType.TYPE_triangularShape;
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[triangleK + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 三角形状パラメータ生成
	            float[][] param = parameters.triangle(DIVISION_TYPE.equalDivision, dim_i, triangleK);
	            
	            for(int k_i = 0; k_i < triangleK; k_i++) {
	                String name = Knowledge.makeFuzzyTermName(DIVISION_TYPE.equalDivision, shapeType, k_i + 1);
	                fuzzySets[dim_i][k_i + 1] = new FuzzyTermTypeForMixed(
	                    name, shapeType, param[k_i], DIVISION_TYPE.equalDivision, triangleK, k_i);
	            }
	        }
	    }

	    // Create
	    Knowledge knowledge = Knowledge.getInstance();
	    knowledge.setFuzzySets(fuzzySets);

	    return;
	}
	
}
