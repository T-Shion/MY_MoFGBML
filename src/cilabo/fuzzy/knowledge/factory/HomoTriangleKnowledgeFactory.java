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
import jfml.term.FuzzyTerm;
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
	 * 点のリストからPointSetShapeTypeを生成
	 * 注意：pointsListは必ずx座標の昇順でソート済みであること
	 * 
	 * @param pointsList 点のリスト（x座標、y座標のペアの配列）、x座標でソート済み
	 * @return PointSetShapeType
	 */
	private PointSetShapeType createPointSetFromList(float[][] pointsList) {
	    // Collections.synchronizedListを使用して、スレッドセーフなリストを作成
	    List<PointType> points = java.util.Collections.synchronizedList(new ArrayList<>(pointsList.length));
	    
	    for(float[] point : pointsList) {
	        PointType p = new PointType();
	        p.setX(point[0]);
	        p.setY(point[1]);
	        points.add(p);
	    }
	    
	    // domainLeftとdomainRightを明示的に設定（0と1）
	    // synchronizedListを使用してConcurrentModificationExceptionを回避
	    return new PointSetShapeType(0f, 1f, points);
	}

	/**
	 * 特定の属性に月の循環性を考慮した12分割の三角型、他を三角形状から構成されるKnowledgeBaseを生成
	 * 
	 * 【循環性の実現】PointSetShapeTypeを使用
	 * ファジィ集合の分割数は12分割（Don't care + 12ヶ月 = 13個）
	 * - 1月: PointSetShapeTypeで2つの三角形を結合
	 *   - tri1: [-2/11, 0, 2/11]
	 *   - tri2: [10/11, 12/11, 14/11]
	 *   - メンバーシップ度は自動的にmax(μ_tri1, μ_tri2)として計算される
	 * - 2月〜11月: 各月1つの通常の三角形
	 * - 12月: PointSetShapeTypeで2つの三角形を結合
	 *   - tri1: [9/11, 11/11, 13/11]
	 *   - tri2: [-3/11, -1/11, 1/11]
	 *   - メンバーシップ度は自動的にmax(μ_tri1, μ_tri2)として計算される
	 * 
	 * 結果: Don't care + 12ヶ月 = 13個のファジィ集合
	 * ファジィ分割数とメンバーシップ関数の数が完全に一致！
	 * 
	 * @param monthDimension 月情報の属性インデックス
	 * @param triangleK 他の属性の三角形状の分割数
	 */
	public void createCyclicMonthTriangle(int monthDimension, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == monthDimension) {
	            int monthCount = 12;
	            // Don't care + 12ヶ月 = 13個のファジィ集合
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[monthCount + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 1月: PointSetShapeTypeで2つの三角形を結合
	            // tri1: [-2/11, 0, 2/11], tri2: [10/11, 12/11, 14/11]
	            // [0,1]範囲内の有効な点を定義：
	            // - (0, 1.0): tri1のピーク
	            // - (2/11, 0.0): tri1の右端
	            // - (10/11, 0.0): tri2の左端
	            // - (1, 0.5): tri2のx=1での値（左側の傾斜）
	            float[][] jan_points = {
	                {0f, 1f},           // tri1のピーク
	                {2f / 11f, 0f},     // tri1の右端
	                {10f / 11f, 0f},    // tri2の左端
	                {1f, 0.5f}          // tri2のx=1での値: (1-10/11)/(12/11-10/11) = 0.5
	            };
	            PointSetShapeType jan_pointSet = createPointSetFromList(jan_points);
	            
	            String jan_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                1);
	            
	            fuzzySets[dim_i][1] = new FuzzyTermTypeForMixed(
	                jan_name, 
	                jan_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                monthCount, 
	                0);  // partition_i = 0（1月）
	            
	            // 2月〜11月: 各月1つの通常の三角形
	            for(int month_i = 1; month_i < monthCount - 1; month_i++) {
	                float peak = (float)month_i / 11f;
	                float left = peak - 2f / 11f;
	                float right = peak + 2f / 11f;
	                
	                float[] tri = new float[] {left, peak, right};
	                String name = Knowledge.makeFuzzyTermName(
	                    DIVISION_TYPE.equalDivision, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    month_i + 1);
	                
	                fuzzySets[dim_i][month_i + 1] = new FuzzyTermTypeForMixed(
	                    name, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    tri, 
	                    DIVISION_TYPE.equalDivision, 
	                    monthCount, 
	                    month_i);  // partition_i = 1〜10（2月〜11月）
	            }
	            
	            // 12月: PointSetShapeTypeで2つの三角形を結合
	            // tri1: [9/11, 11/11, 13/11], tri2: [-3/11, -1/11, 1/11]
	            // [0,1]範囲内の有効な点を定義：
	            // - (0, 0.5): tri2のx=0での値（右側の傾斜）
	            // - (1/11, 0.0): tri2の右端
	            // - (9/11, 0.0): tri1の左端
	            // - (1, 1.0): tri1のピーク
	            float[][] dec_points = {
	                {0f, 0.5f},         // tri2のx=0での値: (1/11-0)/(1/11-(-1/11)) = 0.5
	                {1f / 11f, 0f},     // tri2の右端
	                {9f / 11f, 0f},     // tri1の左端
	                {1f, 1f}            // tri1のピーク
	            };
	            PointSetShapeType dec_pointSet = createPointSetFromList(dec_points);
	            
	            String dec_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                12);
	            
	            fuzzySets[dim_i][12] = new FuzzyTermTypeForMixed(
	                dec_name, 
	                dec_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                monthCount, 
	                11);  // partition_i = 11（12月）
	            
	        } else {
	            // 三角形状（指定された分割数）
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

	/**
	 * 特定の属性に月の循環性を考慮した6分割(奇数番目ピーク)の三角型、他を三角形状から構成されるKnowledgeBaseを生成
	 * 
	 * @param monthDimension 月情報の属性インデックス
	 * @param triangleK 他の属性の三角形状の分割数
	 */
	public void createCyclicMonthTriangle_oddNumber(int monthDimension, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == monthDimension) {
	            int partitionCount = 6;
	            // Don't care + 6個のファジィ集合
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[partitionCount + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 1番目: PointSetShapeTypeで2つの三角形を結合
	            float[][] first_points = {
	                {0f, 1f},           // tri1のピーク
	                {2f / 11f, 0f},     // tri1の右端
	                {10f / 11f, 0f},    // tri2の左端
	                {1f, 0.5f}          // tri2のx=1での値
	            };
	            PointSetShapeType first_pointSet = createPointSetFromList(first_points);
	            
	            String first_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                1);
	            
	            fuzzySets[dim_i][1] = new FuzzyTermTypeForMixed(
	                first_name, 
	                first_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                partitionCount, 
	                0);
	            
	            // 2番目〜6番目: 通常の三角形
	            for(int i = 1; i < partitionCount; i++) {
	                float peak = (float)(i * 2) / 11f;
	                float left = peak - 2f / 11f;
	                float right = peak + 2f / 11f;
	                
	                float[] tri = new float[] {left, peak, right};
	                String name = Knowledge.makeFuzzyTermName(
	                    DIVISION_TYPE.equalDivision, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    i + 1);
	                
	                fuzzySets[dim_i][i + 1] = new FuzzyTermTypeForMixed(
	                    name, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    tri, 
	                    DIVISION_TYPE.equalDivision, 
	                    partitionCount, 
	                    i);
	            }
	            
	        } else {
	            // 三角形状（指定された分割数）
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

	/**
	 * 特定の属性に月の循環性を考慮した6分割(偶数番目ピーク)の三角型、他を三角形状から構成されるKnowledgeBaseを生成
	 * 
	 * @param monthDimension 月情報の属性インデックス
	 * @param triangleK 他の属性の三角形状の分割数
	 */
	public void createCyclicMonthTriangle_evenNumber(int monthDimension, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == monthDimension) {
	            int partitionCount = 6;
	            // Don't care + 6個のファジィ集合
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[partitionCount + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 1番目〜5番目: 通常の三角形
	            for(int i = 0; i < partitionCount - 1; i++) {
	                float peak = (float)(i * 2 + 1) / 11f;
	                float left = peak - 2f / 11f;
	                float right = peak + 2f / 11f;
	                
	                float[] tri = new float[] {left, peak, right};
	                String name = Knowledge.makeFuzzyTermName(
	                    DIVISION_TYPE.equalDivision, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    i + 1);
	                
	                fuzzySets[dim_i][i + 1] = new FuzzyTermTypeForMixed(
	                    name, 
	                    FuzzyTermType.TYPE_triangularShape, 
	                    tri, 
	                    DIVISION_TYPE.equalDivision, 
	                    partitionCount, 
	                    i);
	            }
	            
	            // 6番目: PointSetShapeTypeで2つの三角形を結合
	            float[][] last_points = {
	                {0f, 0.5f},         // tri2のx=0での値
	                {1f / 11f, 0f},     // tri2の右端
	                {9f / 11f, 0f},     // tri1の左端
	                {1f, 1f}            // tri1のピーク
	            };
	            PointSetShapeType last_pointSet = createPointSetFromList(last_points);
	            
	            String last_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                6);
	            
	            fuzzySets[dim_i][6] = new FuzzyTermTypeForMixed(
	                last_name, 
	                last_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                partitionCount, 
	                5);
	            
	        } else {
	            // 三角形状（指定された分割数）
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
	/**
	 * 特定の属性に月の循環性と灌漑期を考慮した三角型、他を三角形状から構成されるKnowledgeBaseを生成
	 * 
	 * 【循環性の実現】PointSetShapeTypeを使用
	 * - 灌漑期前期: 普通に三角形
	 *   - tri: [1/11, 4/11, 7/11]
	 * - 灌漑期後期: 普通に三角形
	 *   - tri: [4/11, 7/11, 10/11]
	 *  - 非灌漑期後期:pointSetShapeTypeで2つの三角形を結合
	 *    - tri1: [-2/11, 1/11, 4/11]
	 *    - tri2: [10/11, 1, 1]
	 *  - 非灌漑期前期:pointSetShapeTypeで2つの三角形を結合
	 *    - tri1: [0, 1/11, 2/11]
	 *    - tri2: [7/11, 10/11, 12/11]
	 * 
	 * @param irrigationPeriodDimension 灌漑期情報の属性インデックス
	 * @param triangleK 他の属性の三角形状の分割数
	 */
	public void createCyclicIrrigationPeriodTriangle_pointSet(int irrigationPeriodDimension, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == irrigationPeriodDimension) {
	            int irrigationPeriodCount = 4;
	            // Don't care + 4つの灌漑期 = 5個のファジィ集合
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[irrigationPeriodCount + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 1. 灌漑期前期: 普通に三角形 [1/11, 4/11, 7/11]
	            float[] irrigationEarly_tri = new float[] {3f / 11f, 5f / 11f, 7f / 11f};
	            String irrigationEarly_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTermType.TYPE_triangularShape, 
	                1);
	            
	            fuzzySets[dim_i][1] = new FuzzyTermTypeForMixed(
	                irrigationEarly_name, 
	                FuzzyTermType.TYPE_triangularShape, 
	                irrigationEarly_tri, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                0);  // partition_i = 0（灌漑期前期）
	            
	            // 2. 灌漑期後期: 普通に三角形 [4/11, 7/11, 10/11]
	            float[] irrigationLate_tri = new float[] {5f / 11f, 7f / 11f, 9f / 11f};
	            String irrigationLate_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTermType.TYPE_triangularShape, 
	                2);
	            
	            fuzzySets[dim_i][2] = new FuzzyTermTypeForMixed(
	                irrigationLate_name, 
	                FuzzyTermType.TYPE_triangularShape, 
	                irrigationLate_tri, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                1);  // partition_i = 1（灌漑期後期）
	            
	            // 3. 非灌漑期後期: PointSetShapeTypeで2つの三角形を結合
	            
	            float[][] nonIrrigationLate_points = {
	                {0f, 1f / 2f},      // tri1のx=0での値: (0-(-2/11))/(1/11-(-2/11)) = 2/3
	                {1f / 11f, 0f},     // tri1のピーク
	                {7f / 11f, 0f},     // tri1の右端
	                {9f / 11f, 1f},    // tri2の左端
	                {1f, 1f}            // tri2のピーク（x=1）
	            };
	            PointSetShapeType nonIrrigationLate_pointSet = createPointSetFromList(nonIrrigationLate_points);
	            
	            String nonIrrigationLate_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                3);
	            
	            fuzzySets[dim_i][3] = new FuzzyTermTypeForMixed(
	                nonIrrigationLate_name, 
	                nonIrrigationLate_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                2);  // partition_i = 2（非灌漑期前期）
	            
	            // 4. 非灌漑期前期: PointSetShapeTypeで2つの三角形を結合
	            float[][] nonIrrigationEarly_points = {
	                {0f, 1f/2f},     // tri2の左端
	                {1f / 11f, 1f},    // tri2のピーク
					{3f / 11f, 1f},           // tri1の左端
	                {5f / 11f, 0f},     // tri1のピーク
	                {1f, 0f},     // tri1の右端
	                
	            };
	            PointSetShapeType nonIrrigationEarly_pointSet = createPointSetFromList(nonIrrigationEarly_points);
	            
	            String nonIrrigationEarly_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                4);
	            
	            fuzzySets[dim_i][4] = new FuzzyTermTypeForMixed(
	                nonIrrigationEarly_name, 
	                nonIrrigationEarly_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                3);  // partition_i = 3（非灌漑期後期）
	            
	        } else {
	            // 三角形状（指定された分割数）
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
	public void createCyclicIrrigationPeriodTriangles(int irrigationPeriodDimension, int triangleK) {
	    // make fuzzy sets
	    FuzzyTermTypeForMixed[][] fuzzySets = new FuzzyTermTypeForMixed[dimension][];
	    
	    for(int dim_i = 0; dim_i < dimension; dim_i++) {
	        if(dim_i == irrigationPeriodDimension) {
	            int irrigationPeriodCount = 4;
	            // Don't care + 4つの灌漑期 = 5個のファジィ集合
	            fuzzySets[dim_i] = new FuzzyTermTypeForMixed[irrigationPeriodCount + 1];
	            
	            // Don't care を追加
	            fuzzySets[dim_i][0] = Knowledge.getInstance().makeDontCare();
	            
	            // 1. 灌漑期前期: 普通に三角形 [1/11, 4/11, 7/11]
	            float[] irrigationEarly_tri = new float[] {1f / 11f, 4f / 11f, 7f / 11f};
	            String irrigationEarly_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTermType.TYPE_triangularShape, 
	                1);
	            
	            fuzzySets[dim_i][1] = new FuzzyTermTypeForMixed(
	                irrigationEarly_name, 
	                FuzzyTermType.TYPE_triangularShape, 
	                irrigationEarly_tri, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                0);  // partition_i = 0（灌漑期前期）
	            
	            // 2. 灌漑期後期: 普通に三角形 [4/11, 7/11, 10/11]
	            float[] irrigationLate_tri = new float[] {4f / 11f, 7f / 11f, 10f / 11f};
	            String irrigationLate_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTermType.TYPE_triangularShape, 
	                2);
	            
	            fuzzySets[dim_i][2] = new FuzzyTermTypeForMixed(
	                irrigationLate_name, 
	                FuzzyTermType.TYPE_triangularShape, 
	                irrigationLate_tri, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                1);  // partition_i = 1（灌漑期後期）
	            
	            // 3. 非灌漑期後期: PointSetShapeTypeで2つの三角形を結合
	            
	            float[][] nonIrrigationLate_points = {
	                {0f, 2f / 3f},      // tri1のx=0での値: (0-(-2/11))/(1/11-(-2/11)) = 2/3
	                {1f / 11f, 1f},     // tri1のピーク
	                {4f / 11f, 0f},     // tri1の右端
	                {10f / 11f, 0f},    // tri2の左端
	                {1f, 1f / 3f}            // tri2のピーク（x=1）
	            };
	            PointSetShapeType nonIrrigationLate_pointSet = createPointSetFromList(nonIrrigationLate_points);
	            
	            String nonIrrigationLate_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                3);
	            
	            fuzzySets[dim_i][3] = new FuzzyTermTypeForMixed(
	                nonIrrigationLate_name, 
	                nonIrrigationLate_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                2);  // partition_i = 2（非灌漑期前期）
	            
	            // 4. 非灌漑期前期: PointSetShapeTypeで2つの三角形を結合
	            float[][] nonIrrigationEarly_points = {
	                {0f, 1f/3f},     // tri2の左端
	                {1f / 11f, 0f},    // tri2のピーク
					{7f / 11f, 0f},           // tri1の左端
	                {10f / 11f, 1f},     // tri1のピーク
	                {1f, 1f /3f},     // tri1の右端
	                
	            };
	            PointSetShapeType nonIrrigationEarly_pointSet = createPointSetFromList(nonIrrigationEarly_points);
	            
	            String nonIrrigationEarly_name = Knowledge.makeFuzzyTermName(
	                DIVISION_TYPE.equalDivision, 
	                FuzzyTerm.TYPE_pointSetShape, 
	                4);
	            
	            fuzzySets[dim_i][4] = new FuzzyTermTypeForMixed(
	                nonIrrigationEarly_name, 
	                nonIrrigationEarly_pointSet, 
	                DIVISION_TYPE.equalDivision, 
	                irrigationPeriodCount, 
	                3);  // partition_i = 3（非灌漑期後期）
	            
	            
	            
	        } else {
	            // 三角形状（指定された分割数）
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

    /**
	 * Time属性(属性のインデックス=0)に月の循環性と灌漑期を考慮した三角型、他を三角形状から構成されるKnowledgeBaseを生成
	 * 最初の月を０とすると，71か月あるので終端は70/70となる．つまり一目盛り1/70となる．
	 * 
	 * 【循環性の実現】三角形と台形を使用し，各期の三角形や台形型を結合する．そして４つのファジィ集合を表現する
	 * - 灌漑期前期: 最初の三角形は[-1/70, 1/70, 3/70]となる．そのあと１２か月ごとに三角形を生成する．最後の三角形は[59/70, 61/70, 63/70]となる．
	 * - 灌漑期後期: 最初の三角形は[1/70, 3/70, 5/70]となる．そのあと１２か月ごとに三角形を生成する．最後の三角形は[61/70, 63/70, 65/70]となる．
	 * - 非灌漑期前期: 最初の台形は[3/70, 5/70, 7/70, 9/70]となる．そのあと１２か月ごとに台形を生成する．最後の台形は[63/70, 65/70, 67/70, 69/70]となる．
	 * - 非灌漑期後期: 最初の台形は[-5/70, -3/70, -1/70, 1/70]となる．そのあと１２か月ごとに台形を生成する．最後の台形は[67/70, 69/70, 71/70, 73/70]となる．
	 * 
	 * @param irrigationPeriodDimension 灌漑期情報の属性インデックス
	 * @param triangleK 他の属性の三角形状の分割数
	 */
	            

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
