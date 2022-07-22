def three_three_images():
    import cv2 
    import glob
    import os

    mag = 100
    num_of_sample = 9

    def concatenate_image(filename):
        """ 3×3 image concatenate"""

        list_img = [cv2.imread(i) for i in glob.glob(f"../results/correlogram/{filename}*.png")]

        list_img1 = list_img[:3]    # first row
        list_img2 = list_img[3:6]   # second row
        list_img3 = list_img[6:9]    # third row


        img_join1 = cv2.hconcat(list_img1)
        img_join2 = cv2.hconcat(list_img2)
        img_join3 = cv2.hconcat(list_img3) 

        cv2.imwrite(f"../results/correlogram/{filename}_mag{mag}_n{num_of_sample}.png", cv2.vconcat([img_join1, img_join2, img_join3]))



    """
    connection_pattern = ["PYR_PYR", "PYR_BAS", "PYR_OLM", "BAS_PYR", "BAS_BAS", "OLM_PYR",
                          "GABA_ACh", "GABA_Glu", "ACh_GABA", "ACh_Glu", "Glu_GABA", "Glu_Ach",
                          "ACh_OLM", "ACh_BAS", "ACh_PYR", "GABA_OLM", "GABA_BAS", "Glu_OLM", "Glu_BAS", "Glu_PYR",
                          "PYR_LS", "LS_GABA", "LS_ACh" ]
    """


    # only existing file
    con_pattern = glob.glob(f"../results/correlogram/*.png")
    con_pattern = [os.path.split(i)[1] for i in con_pattern]
    con_pattern = [i.split("_") for i in con_pattern]
    con_pattern = [i[0] + "_" + i[1] for i in con_pattern]

    con_pattern = list(set(con_pattern))


    for filename in con_pattern:
        concatenate_image(filename)
        
        
        
if __name__ == '__main__':
    three_three_images()