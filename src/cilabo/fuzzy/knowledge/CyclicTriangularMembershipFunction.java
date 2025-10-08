package cilabo.fuzzy.knowledge;

import java.util.ArrayList;

import jfml.membershipfunction.MembershipFunction;

/**
 * 循環性を持つ三角形型メンバーシップ関数
 * 2つの三角形のOR結合（最大値）を計算
 * スレッドセーフな実装
 * 
 * @author TakasakiShion
 */
public class CyclicTriangularMembershipFunction extends MembershipFunction {
    
    /** 1つ目の三角形のパラメータ [left, peak, right] */
    private final float[] tri1;
    
    /** 2つ目の三角形のパラメータ [left, peak, right] */
    private final float[] tri2;
    
    /**
     * コンストラクタ
     * @param tri1 1つ目の三角形 [left, peak, right]
     * @param tri2 2つ目の三角形 [left, peak, right]
     * @param domainLeft 定義域の左端
     * @param domainRight 定義域の右端
     */
    public CyclicTriangularMembershipFunction(float[] tri1, float[] tri2, float domainLeft, float domainRight) {
        super();
        this.tri1 = tri1.clone();  // 不変性を保証
        this.tri2 = tri2.clone();
        // setterメソッドを使用してdomainを設定
        this.setDomainLeft(domainLeft);
        this.setDomainRight(domainRight);
    }
    
    /**
     * 三角形のメンバーシップ度を計算
     * @param x 入力値
     * @param left 三角形の左端
     * @param peak 三角形のピーク
     * @param right 三角形の右端
     * @return メンバーシップ度
     */
    private float triangularMembership(float x, float left, float peak, float right) {
        if (x <= left || x >= right) {
            return 0f;
        } else if (x <= peak) {
            // 左側の傾斜
            return (x - left) / (peak - left);
        } else {
            // 右側の傾斜
            return (right - x) / (right - peak);
        }
    }
    
    @Override
    public float getMembershipDegree(float x) {
        // 2つの三角形のメンバーシップ度を計算
        float mu1 = triangularMembership(x, tri1[0], tri1[1], tri1[2]);
        float mu2 = triangularMembership(x, tri2[0], tri2[1], tri2[2]);
        
        // OR結合（最大値）
        return Math.max(mu1, mu2);
    }
    
    @Override
    public ArrayList<Float> getXValuesDefuzzifier() {
        // 非ファジィ化用のx値のリストを返す
        // 2つの三角形のピーク値を返す
        ArrayList<Float> values = new ArrayList<>();
        
        // getterメソッドを使用してdomainを取得
        float dLeft = (float)getDomainLeft();
        float dRight = (float)getDomainRight();
        
        // tri1のピークが[domainLeft, domainRight]範囲内なら追加
        if (tri1[1] >= dLeft && tri1[1] <= dRight) {
            values.add(tri1[1]);
        }
        
        // tri2のピークが[domainLeft, domainRight]範囲内なら追加
        if (tri2[1] >= dLeft && tri2[1] <= dRight) {
            values.add(tri2[1]);
        }
        
        return values;
    }
    
    public MembershipFunction copy() {
        return new CyclicTriangularMembershipFunction(tri1, tri2, (float)getDomainLeft(), (float)getDomainRight());
    }
    
    @Override
    public String toString() {
        return "CyclicTriangular[tri1=[" + tri1[0] + "," + tri1[1] + "," + tri1[2] + "], " +
               "tri2=[" + tri2[0] + "," + tri2[1] + "," + tri2[2] + "]]";
    }
}

