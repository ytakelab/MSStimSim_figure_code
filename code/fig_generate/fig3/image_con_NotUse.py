import cv2 


def concatenate_FFT():
    """ 2×2 image concatenate """

    list_img = [cv2.imread("./FFT/HPC_FFT_delta.png"), cv2.imread("./FFT/HPC_FFT_theta.png"), cv2.imread("./FFT/HPC_FFT_beta.png"), cv2.imread("./FFT/HPC_FFT_gamma.png") ]

    list_img1 = list_img[:2]    # first row
    list_img2 = list_img[2:4]   # second row

    img_join1 = cv2.hconcat(list_img1)
    img_join2 = cv2.hconcat(list_img2)


    cv2.imwrite(f"FFT_con.png", cv2.vconcat([img_join1, img_join2]))






def concatenate_Box():
    """ 3×3×1 image concatenate """

    filenames = ["Box_HPC_PYR", "Box_HPC_BAS", "Box_HPC_OLM", "Box_MS_Glu", "Box_MS_GABA", "Box_MS_ACh", "Box_LS_GABA", "fake_white", "fake_white"]
    list_img = [cv2.imread(f"./firingrate/{filename}.png") for filename in filenames]

    list_img1 = list_img[:3]    # first row
    list_img2 = list_img[3:6]   # second row
    list_img3 = list_img[6:9]     # third row

    img_join1 = cv2.hconcat(list_img1)
    img_join2 = cv2.hconcat(list_img2)
    img_join3 = cv2.hconcat(list_img3)


    cv2.imwrite(f"Box_con.png", cv2.vconcat([img_join1, img_join2, img_join3]))







def concatenate_CC():
    """ 3×3×1 image concatenate """

    filenames = ["HPC_PYR_CC", "HPC_BAS_CC", "HPC_OLM_CC", "MS_Glu_CC", "MS_GABA_CC", "MS_ACh_CC", "LS_GABA_CC", "fake_white", "fake_white"]
    list_img = [cv2.imread(f"./firingrate/{filename}.png") for filename in filenames]

    list_img1 = list_img[:3]    # first row
    list_img2 = list_img[3:6]   # second row
    list_img3 = list_img[6:9]     # third row

    img_join1 = cv2.hconcat(list_img1)
    img_join2 = cv2.hconcat(list_img2)
    img_join3 = cv2.hconcat(list_img3)


    cv2.imwrite(f"CC_con.png", cv2.vconcat([img_join1, img_join2, img_join3]))



concatenate_FFT()
concatenate_Box()
concatenate_CC()


