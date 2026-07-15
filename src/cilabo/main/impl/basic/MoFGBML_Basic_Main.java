package cilabo.main.impl.basic;

import java.io.File;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

import javax.xml.transform.TransformerException;

import org.apache.commons.lang3.tuple.Pair;
import org.uma.jmetal.component.termination.Termination;
import org.uma.jmetal.component.termination.impl.TerminationByEvaluations;
import org.uma.jmetal.operator.crossover.CrossoverOperator;
import org.uma.jmetal.operator.mutation.MutationOperator;
import org.uma.jmetal.problem.Problem;
import org.uma.jmetal.util.JMetalException;
import org.uma.jmetal.util.SolutionListUtils;
import org.uma.jmetal.util.observer.impl.EvaluationObserver;
import org.uma.jmetal.util.pseudorandom.JMetalRandom;

import cilabo.data.DataSet;
import cilabo.data.DataSetManager;
import cilabo.data.Input;
import cilabo.data.pattern.impl.Pattern_MultiClass;
import cilabo.fuzzy.classifier.Classifier;
import cilabo.fuzzy.classifier.classification.Classification;
import cilabo.fuzzy.classifier.classification.impl.SingleWinnerRuleSelection;
import cilabo.fuzzy.classifier.impl.Classifier_basic;
import cilabo.fuzzy.knowledge.factory.HomoTriangleKnowledgeFactory;
import cilabo.fuzzy.knowledge.membershipParams.Parameters;
import cilabo.fuzzy.rule.Rule.RuleBuilder;
import cilabo.fuzzy.rule.antecedent.factory.impl.HeuristicRuleGenerationMethod;
import cilabo.fuzzy.rule.consequent.factory.impl.MoFGBML_Learning_MultiLabel;
import cilabo.fuzzy.rule.impl.Rule_MultiClass;
import cilabo.gbml.algorithm.HybridMoFGBMLwithNSGAII;
import cilabo.gbml.objectivefunction.michigan.RuleLength;
import cilabo.gbml.objectivefunction.pittsburgh.ErrorRate;
import cilabo.gbml.objectivefunction.pittsburgh.HammingLoss;
import cilabo.gbml.operator.crossover.HybridGBMLcrossover;
import cilabo.gbml.operator.crossover.MichiganCrossover;
import cilabo.gbml.operator.crossover.PittsburghCrossover;
import cilabo.gbml.operator.mutation.PittsburghMutation;
import cilabo.gbml.problem.pittsburghFGBML_Problem.impl.PittsburghFGBML_Basic;
import cilabo.gbml.solution.michiganSolution.AbstractMichiganSolution;
import cilabo.gbml.solution.michiganSolution.MichiganSolution.MichiganSolutionBuilder;
import cilabo.gbml.solution.michiganSolution.impl.MichiganSolution_Basic;
import cilabo.gbml.solution.pittsburghSolution.impl.PittsburghSolution_Basic;
import cilabo.main.Consts;
import cilabo.main.ExperienceParameter;
import cilabo.utility.Output;
import cilabo.utility.Parallel;
import cilabo.utility.Random;
import xml.XML_manager;

/**
 * @version 1.0
 *
 * FAN2021時点
 */
public class MoFGBML_Basic_Main {
	public static void main(String[] args) throws JMetalException, FileNotFoundException {
		String sep = File.separator;

		/* ********************************************************* */
		System.out.println();
		System.out.println("==== INFORMATION ====");
		System.out.println("main: " + MoFGBML_Basic_Main.class.getCanonicalName());
		String version = "1.0";
		System.out.println("version: " + version);
		System.out.println();
		System.out.println("Algorithm: Hybrid-style Multiobjective Fuzzy Genetics-Based Machine Learning");
		System.out.println("EMOA: NSGA-II");
		System.out.println();
		/* ********************************************************* */
		// Load consts.properties
		Consts.set("consts");
		// make result directory
		Output.mkdirs(Consts.ROOTFOLDER);


		// set command arguments to static variables
		MoFGBML_Basic_CommandLineArgs.loadArgs(MoFGBML_Basic_CommandLineArgs.class.getCanonicalName(), args);
		// Output constant parameters
		String fileName = Consts.EXPERIMENT_ID_DIR + sep + "Consts.txt";
		Output.writeln(fileName, Consts.getString(), true);
		Output.writeln(fileName, MoFGBML_Basic_CommandLineArgs.getParamsString(), true);
		XML_manager.getInstance().addElement(XML_manager.getInstance().getRoot(), Consts.toElement());

		// Initialize ForkJoinPool
		Parallel.getInstance().initLearningForkJoinPool(MoFGBML_Basic_CommandLineArgs.parallelCores);

		System.out.println("Processors: " + Runtime.getRuntime().availableProcessors() + " ");
		System.out.print("args: ");
		for(int i = 0; i < args.length; i++) {
			System.out.print(args[i] + " ");
		}


		System.out.println();
		System.out.println("=====================");
		System.out.println();

		/* ********************************************************* */
		System.out.println("==== EXPERIMENT =====");
		Date start = new Date();
		System.out.println("START: " + start);

		/* Random Number ======================= */
		Random.getInstance().initRandom(Consts.RAND_SEED);
		JMetalRandom.getInstance().setSeed(Consts.RAND_SEED);

		/* Load Dataset ======================== */
		ExperienceParameter.classlabel = ExperienceParameter.CLASS_LABEL.Multi;
		Input.loadTrainTestFiles_MultiClass(MoFGBML_Basic_CommandLineArgs.trainFile, MoFGBML_Basic_CommandLineArgs.testFile);
		DataSet<Pattern_MultiClass> test = getMultiClassDataSet(DataSetManager.getInstance().getTests().get(0));
		DataSet<Pattern_MultiClass> train = getMultiClassDataSet(DataSetManager.getInstance().getTrains().get(0));

		/** XML ファイル出力用インスタンスの生成*/
		XML_manager.getInstance();

		/* Run MoFGBML algorithm =============== */
		HybridStyleMoFGBML(train, test);//
		/* ===================================== */

		try {
			XML_manager.getInstance().output(Consts.EXPERIMENT_ID_DIR);
		} catch (TransformerException | IOException e) {
			e.printStackTrace();
		}
		Date end = new Date();
		System.out.println("END: " + end);
		System.out.println("=====================");
		/* ********************************************************* */

		System.exit(0);
	}

	/**
	 *
	 */
	public static void HybridStyleMoFGBML (DataSet<Pattern_MultiClass> train, DataSet<Pattern_MultiClass> test) {
		Random.getInstance().initRandom(2022);
		String sep = File.separator;
		
		//membershipFunctionの形状を決定
		Parameters parameters = new Parameters(train);
		HomoTriangleKnowledgeFactory KnowledgeFactory = new HomoTriangleKnowledgeFactory(parameters);
		KnowledgeFactory.create2_3_4_5();//ファジィメンバーシップ関数の分割数を決定&デフォルトの
		
		/* 台形型メンバーシップ関数の各台形状を完全に個別指定する
		float[][] trapezoidParams = new float[2][4];
		// 1番目の台形状: [0, 0, 0.3, 0.7]
		trapezoidParams[0] = new float[] {0f, 0f, 0.3f, 0.7f};
		// 2番目の台形状: [0.3, 0.7, 1, 1]
		trapezoidParams[1] = new float[] {0.3f, 0.7f, 1f, 1f};
		KnowledgeFactory.createCustomTrapezoidTriangle(0, trapezoidParams, 2,5);// 台形にする属性のインデックス，形状，台形の分割数，三角型の分割数
		*/
		//台形状とその補集合を使用する場合
		// 1つ目の台形状のパラメータ [a, b, c, d]
		// float[] firstTrapezoidParams = new float[] {3f / 11f, 5.9f / 11f, 6.1f / 11f, 9f / 11f};
		// 属性0を台形状とその補集合、他を三角形状（5分割）に設定
		// KnowledgeFactory.createTrapezoidComplementTriangle(0, firstTrapezoidParams, 5);
		
		
		// 月の循環性を考慮したメンバーシップ関数（PointSetShapeType使用）
		// 属性0を月の循環性を考慮した12分割の三角型、他を三角形状（5分割）に設定
		// ファジィ集合の分割数：Don't care + 12ヶ月 = 13個
		// 1月と12月はPointSetShapeTypeで2つの三角形を結合し、循環性を正確に表現：
		// - 1月: PointSetで[-2/11, 0, 2/11]と[10/11, 12/11, 14/11]を結合 → partition_i = 0
		// - 2月〜11月: 各月1つの通常の三角形 → partition_i = 1〜10
		// - 12月: PointSetで[9/11, 11/11, 13/11]と[-3/11, -1/11, 1/11]を結合 → partition_i = 11
		// メンバーシップ度は線形補間により、2つの三角形のOR結合（最大値）が自動的に計算される
		// ファジィ分割数とメンバーシップ関数の数が完全に一致！
		// KnowledgeFactory.createCyclicMonthTriangle(0, 5);

		//灌漑期を考慮したメンバーシップ関数（PointSetShapeType使用）
		//属性0を灌漑期を考慮した4分割の三角型、他を三角形状（5分割）に設定
		//ファジィ集合の分割数：Don't care + 4つの灌漑期 = 5個のファジィ集合
		//灌漑期前期：普通に三角形 → partition_i = 0
		//灌漑期後期：普通に三角形 → partition_i = 1
		//非灌漑期後期：PointSetShapeTypeで2つの三角形を結合 → partition_i = 2
		//非灌漑期前期：PointSetShapeTypeで2つの三角形を結合 → partition_i = 3
		//メンバーシップ度は線形補間により、2つの三角形のOR結合（最大値）が自動的に計算される
		//ファジィ分割数とメンバーシップ関数の数が完全に一致！
		//KnowledgeFactory.createCyclicIrrigationPeriodTriangles(0, 5);

		List<Pair<Integer, Integer>> bounds_Michigan = AbstractMichiganSolution.makeBounds();
		int numberOfObjectives_Michigan = 1;
		int numberOfConstraints_Michigan = 0;

		int numberOfvariables_Pittsburgh = Consts.INITIATION_RULE_NUM;
		int numberOfObjectives_Pittsburgh = 2;
		int numberOfConstraints_Pittsburgh = 0;

		RuleBuilder<Rule_MultiClass, ?, ?> ruleBuilder = new Rule_MultiClass.RuleBuilder_MultiClas(
				new HeuristicRuleGenerationMethod(train),
				new MoFGBML_Learning_MultiLabel(train));

		MichiganSolutionBuilder<MichiganSolution_Basic<Rule_MultiClass>> michiganSolutionBuilder
			= new MichiganSolution_Basic.MichiganSolutionBuilder_Basic<Rule_MultiClass>(
					bounds_Michigan,
					numberOfObjectives_Michigan,
					numberOfConstraints_Michigan,
					ruleBuilder);

		Classification<MichiganSolution_Basic<Rule_MultiClass>> classification = new SingleWinnerRuleSelection<MichiganSolution_Basic<Rule_MultiClass>>();

		Classifier<MichiganSolution_Basic<Rule_MultiClass>> classifier = new Classifier_basic<>(classification);

		/* MOP: Multi-objective Optimization Problem */
		Problem<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> problem =
				new PittsburghFGBML_Basic<MichiganSolution_Basic<Rule_MultiClass>>(
						numberOfvariables_Pittsburgh,
						numberOfObjectives_Pittsburgh,
						numberOfConstraints_Pittsburgh,
						train,
						michiganSolutionBuilder,
						classifier);


		/* Crossover: Hybrid-style GBML specific crossover operator. */
		double crossoverProbability = 1.0;

		/* Michigan operation */
		CrossoverOperator<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> michiganX
				= new MichiganCrossover<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>, MichiganSolution_Basic<Rule_MultiClass>>(Consts.MICHIGAN_CROSS_RT, train);
		/* Pittsburgh operation */
		CrossoverOperator<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> pittsburghX
				= new PittsburghCrossover<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>, MichiganSolution_Basic<Rule_MultiClass>>(Consts.PITTSBURGH_CROSS_RT);
		/* Hybrid-style crossover */
		CrossoverOperator<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> crossover
				= new HybridGBMLcrossover<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>, MichiganSolution_Basic<Rule_MultiClass>>(crossoverProbability, Consts.MICHIGAN_OPE_RT, michiganX, pittsburghX);
		/* Mutation: Pittsburgh-style GBML specific mutation operator. */
		MutationOperator<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> mutation
				= new PittsburghMutation<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>, MichiganSolution_Basic<Rule_MultiClass>>(train);

		/* Termination: Number of total evaluations */
		Termination termination = new TerminationByEvaluations(Consts.TERMINATE_EVALUATION);


		/* Algorithm: Hybrid-style MoFGBML with NSGA-II */
		HybridMoFGBMLwithNSGAII<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> algorithm
			= new HybridMoFGBMLwithNSGAII<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>(problem,
											Consts.POPULATION_SIZE,
											Consts.OFFSPRING_POPULATION_SIZE,
											Consts.OUTPUT_FREQUENCY,
											Consts.EXPERIMENT_ID_DIR,
											crossover,
											mutation,
											termination);

		/* Running observation */
		EvaluationObserver evaluationObserver = new EvaluationObserver(Consts.OUTPUT_FREQUENCY);
		algorithm.getObservable().register(evaluationObserver);

		/* === GA RUN === */
		algorithm.run();
		/* ============== */

		/* Non-dominated solutions in final generation */
		List<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> nonDominatedSolutions = algorithm.getResult();

		/* archive population */
		Set<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> ARC = algorithm.getArchivePopulation();

		List<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> ARCList = new ArrayList<>(ARC);

		/*アーカイブから非劣解を抽出（分割なしversion）*/
		//List<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_Basic>>> nonDominatedSolutionsARC = SolutionListUtils.getNonDominatedSolutions(ARCList);

		/*アーカイブから非劣解を抽出（分割ありversion）*/
		//サブリスト数（暫定で100に設定）
		int numberOfSublists = 100;

		//サブリストを格納するリスト
		List<List<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>> partitionedList = new ArrayList<>();

		//分割に用いるパラメータの算出
		int totalSize = ARCList.size();
        int chunkSize = totalSize / numberOfSublists;
        int remainder = totalSize % numberOfSublists;
        int start = 0;

        // 元のリストの要素をサブリストに分割
        for (int i = 0; i < numberOfSublists; i++) {
            int end = start + chunkSize + (i < remainder ? 1 : 0);
            partitionedList.add(new ArrayList<>(ARCList.subList(start, end)));
            start = end;
        }

        // partitionedList内の各サブリストにgetNonDominatedSolutionsを適用し、結果を統合
        List<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> mergedList = partitionedList.stream()
                .flatMap(list -> SolutionListUtils.getNonDominatedSolutions(list).stream())
                .collect(Collectors.toList());

        //�		//Results of final generation
	    ArrayList<String> strs = new ArrayList<>();
	    String str = "pop,train_exact_match_error,train_hamming_loss,NR,RL,Cover,CFmean,test_exact_match_error,test_hamming_loss";
	    strs.add(str);

	    for(int i = 0; i < nonDominatedSolutions.size(); i++) {
            double hammingLossTrain = nonDominatedSolutions.get(i).getObjective(0);
            ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> errorRateFuncTrain
                = new ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
            double errorRatetrain = errorRateFuncTrain.function(nonDominatedSolutions.get(i), train);
            double NR = nonDominatedSolutions.get(i).getObjective(1);
            RuleLength<MichiganSolution_Basic<Rule_MultiClass>> RuleLengthFunc = new RuleLength<MichiganSolution_Basic<Rule_MultiClass>>();
            double TotalRuleLength = 0;
            for (int j = 0; j < nonDominatedSolutions.get(i).getNumberOfVariables(); j++) {
                 double RuleLength = RuleLengthFunc.function(nonDominatedSolutions.get(i).getVariable(j));
                 TotalRuleLength += RuleLength;
            }

            double TotalCover = 0;
            for (int j = 0; j < nonDominatedSolutions.get(i).getNumberOfVariables(); j++) {

            	 double Cover = 0;
            	 List<Double> support = new ArrayList<Double>();

            	 for (int k = 0; k < train.getNdim(); k++) {
            		  if (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) != 0) {

            			  if ((nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 1) ||
            				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 2) ||
            				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 4)){
            				   support.add(1.0);
            			  }else if ((nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 3) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 5) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 11) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 12) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 13)){
                				   support.add(1.0/2);
            			  }else if ((nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 6) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 9)){
                				   support.add(1.0/3);
            			  }else if ((nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 7) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 8)){
           				   support.add(2.0/3);
       			          }else if ((nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 10) ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 14)){
           				   support.add(1.0/4);
       			          }
            		  }
            	 }
            	 if (!support.isEmpty()) {
            	     Cover = support.stream().reduce(1.0, (a, b) -> a * b);
                    	 TotalCover += Cover;
                  }
            }

            double TotalRW = 0;
            for (int j = 0; j < nonDominatedSolutions.get(i).getNumberOfVariables(); j++) {
                TotalRW += getAverageRuleWeight(nonDominatedSolutions.get(i).getVariable(j).getRuleWeight().getRuleWeightValue());
            }
            double AveRW = TotalRW/(nonDominatedSolutions.get(i).getNumberOfVariables());


            ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> function1
			= new ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
		    double errorRatetest = function1.function(nonDominatedSolutions.get(i), test);
            HammingLoss<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> function1Hamming
            = new HammingLoss<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
		    double hammingLossTest = function1Hamming.function(nonDominatedSolutions.get(i), test);

	    	str = String.valueOf(i);
	    	str += "," + errorRatetrain;
	    	str += "," + hammingLossTrain;
	    	str += "," + NR;
	    	str += "," + TotalRuleLength;
	    	str += "," + TotalCover;
	    	str += "," + AveRW;
	    	str += "," + errorRatetest;
	    	str += "," + hammingLossTest;
	    	strs.add(str);
	    } ||
                				  (nonDominatedSolutions.get(i).getVariable(j).getVariable(k) == 8)){
           				   support	    //Results of archive population
	    ArrayList<String> strsARC = new ArrayList<>();
	    String strARC = "pop,train_exact_match_error,train_hamming_loss,NR,RL,Cover,CFmean,test_exact_match_error,test_hamming_loss";
	    strsARC.add(strARC);

	    for(int i = 0; i < nonDominatedSolutionsARC.size(); i++) {
            double hammingLossTrainARC = nonDominatedSolutionsARC.get(i).getObjective(0);
            ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> errorRateFuncTrainARC
                = new ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
            double errorRatetrainARC = errorRateFuncTrainARC.function(nonDominatedSolutionsARC.get(i), train);
            double NRARC = nonDominatedSolutionsARC.get(i).getObjective(1);
            RuleLength<MichiganSolution_Basic<Rule_MultiClass>> RuleLengthFuncARC = new RuleLength<MichiganSolution_Basic<Rule_MultiClass>>();
            double TotalRuleLengthARC = 0;
            for (int j = 0; j < nonDominatedSolutionsARC.get(i).getNumberOfVariables(); j++) {
                 double RuleLengthARC = RuleLengthFuncARC.function(nonDominatedSolutionsARC.get(i).getVariable(j));
                 TotalRuleLengthARC += RuleLengthARC;
            }

            double TotalCoverARC = 0;
            for (int j = 0; j < nonDominatedSolutionsARC.get(i).getNumberOfVariables(); j++) {

            	 double CoverARC = 0;
            	 List<Double> supportARC = new ArrayList<Double>();

            	 for (int k = 0; k < train.getNdim(); k++) {
            		  if (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) != 0) {

            			  if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 1) ||
            				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 2) ||
            				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 4)){
            				   supportARC.add(1.0);
            			  }else if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 3) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 5) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 11) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 12) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 13)){
                				   supportARC.add(1.0/2);
            			  }else if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 6) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 9)){
                				   supportARC.add(1.0/3);
            			  }else if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 7) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 8)){
           				   supportARC.add(2.0/3);
       			          }else if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 10) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 14)){
           				   supportARC.add(1.0/4);
       			          }
            		  }
            	 }
            	 if (!supportARC.isEmpty()) {
            	     CoverARC = supportARC.stream().reduce(1.0, (a, b) -> a * b);
                    	 TotalCoverARC += CoverARC;
                  }
            }

            double TotalRWARC = 0;
            for (int j = 0; j < nonDominatedSolutionsARC.get(i).getNumberOfVariables(); j++) {
                TotalRWARC += getAverageRuleWeight(nonDominatedSolutionsARC.get(i).getVariable(j).getRuleWeight().getRuleWeightValue());
            }
            double AveRWARC = TotalRWARC/(nonDominatedSolutionsARC.get(i).getNumberOfVariables());

            ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> function1ARC
			= new ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
		    double errorRatetestARC = function1ARC.function(nonDominatedSolutionsARC.get(i), test);
            HammingLoss<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> function1ARCHamming
            = new HammingLoss<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
		    double hammingLossTestARC = function1ARCHamming.function(nonDominatedSolutionsARC.get(i), test);

	    	strARC = String.valueOf(i);
	    	strARC += "," + errorRatetrainARC;
	    	strARC += "," + hammingLossTrainARC;
	    	strARC += "," + NRARC;
	    	strARC += "," + TotalRuleLengthARC;
	    	strARC += "," + TotalCoverARC;
	    	strARC += "," + AveRWARC;
	    	strARC += "," + errorRatetestARC;
	    	strARC += "," + hammingLossTestARC;
	    	strsARC.add(strARC);
	    }    				   supportARC.add(2.0/3);
       			          }else if ((nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 10) ||
                				  (nonDominatedSolutionsARC.get(i).getVariable(j).getVariable(k) == 14)){
           				   supportARC.add(1.0/4);
       			          }
            		  }
            	 }
            	 if (!supportARC.isEmpty()) {
            	     CoverARC = supportARC.stream().reduce(1.0, (a, b) -> a * b);
                   	 TotalCoverARC += CoverARC;
                 }
            }

            double TotalRWARC = 0;
            for (int j = 0; j < nonDominatedSolutionsARC.get(i).getNumberOfVariables(); j++) {
                TotalRWARC += getAverageRuleWeight(nonDominatedSolutionsARC.get(i).getVariable(j).getRuleWeight().getRuleWeightValue());
            }
            double AveRWARC = TotalRWARC/(nonDominatedSolutionsARC.get(i).getNumberOfVariables());

            ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>> function1ARC
			= new ErrorRate<PittsburghSolution_Basic<MichiganSolution_Basic<Rule_MultiClass>>>();
		    double errorRatetestARC = function1ARC.function(nonDominatedSolutionsARC.get(i), test);

	    	strARC = String.valueOf(i);
	    	strARC += "," + errorRatetrainARC;
	    	strARC += "," + NRARC;
	    	strARC += "," + TotalRuleLengthARC;
	    	strARC += "," + TotalCoverARC;
	    	strARC += "," + AveRWARC;
	    	strARC += "," + errorRatetestARC;
	    	strsARC.add(strARC);
	    }
	    String fileNameARC = Consts.EXPERIMENT_ID_DIR + sep + "resultsARC.csv";
	    Output.writeln(fileNameARC, strsARC, false);

		return;
	}

	private static double getAverageRuleWeight(Object ruleWeightValue) {
		if(ruleWeightValue instanceof Double) {
			return (Double) ruleWeightValue;
		}
		if(ruleWeightValue instanceof Double[]) {
			Double[] multiRuleWeight = (Double[])ruleWeightValue;
			if(multiRuleWeight.length == 0) {
				return 0.0;
			}
			double sum = 0.0;
			for(Double w : multiRuleWeight) {
				sum += w;
			}
			return sum / multiRuleWeight.length;
		}
		throw new IllegalArgumentException("Unsupported rule weight type: " + ruleWeightValue.getClass());
	}

	@SuppressWarnings("unchecked")
	private static DataSet<Pattern_MultiClass> getMultiClassDataSet(DataSet<?> dataSet) {
		return (DataSet<Pattern_MultiClass>) dataSet;
	}
}
