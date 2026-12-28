/* macOS runs the Dvorak input source, the keyboard sends QWERTY *positions*.
 * DV_x = "the QWERTY keycode that PRODUCES the Dvorak character x".
 * Use these for shortcuts (Cmd+C is Cmd + the key that types Dvorak 'c', i.e. QWERTY I)
 * and for punctuation (the QWERTY [ key types '/' in Dvorak). Number row is identical. */
#pragma once

/* letters: Dvorak letter -> QWERTY position */
#define DV_A A
#define DV_B N
#define DV_C I
#define DV_D H
#define DV_E D
#define DV_F Y
#define DV_G U
#define DV_H J
#define DV_I G
#define DV_J C
#define DV_K V
#define DV_L P
#define DV_M M
#define DV_N L
#define DV_O S
#define DV_P R
#define DV_Q X
#define DV_R O
#define DV_S SEMI
#define DV_T K
#define DV_U F
#define DV_V DOT
#define DV_W COMMA
#define DV_X B
#define DV_Y T
#define DV_Z FSLH

/* punctuation */
#define DV_SQT    Q            /* '  */
#define DV_DQT    LS(Q)        /* "  */
#define DV_COMMA  W            /* ,  */
#define DV_LT     LS(W)        /* <  */
#define DV_DOT    E            /* .  */
#define DV_GT     LS(E)        /* >  */
#define DV_SEMI   Z            /* ;  */
#define DV_COLON  LS(Z)        /* :  */
#define DV_SLASH  LBKT         /* /  */
#define DV_QMARK  LS(LBKT)     /* ?  */
#define DV_EQUAL  RBKT         /* =  */
#define DV_PLUS   LS(RBKT)     /* +  */
#define DV_MINUS  SQT          /* -  */
#define DV_UNDER  LS(SQT)      /* _  */
#define DV_LBKT   MINUS        /* [  */
#define DV_LBRC   LS(MINUS)    /* {  */
#define DV_RBKT   EQUAL        /* ]  */
#define DV_RBRC   LS(EQUAL)    /* }  */
#define DV_BSLH   BSLH         /* \  */
#define DV_PIPE   LS(BSLH)     /* |  */
#define DV_GRAVE  GRAVE        /* `  */
#define DV_TILDE  LS(GRAVE)    /* ~  */

/* shifted number row (same in Dvorak) */
#define DV_EXCL LS(N1)
#define DV_AT   LS(N2)
#define DV_HASH LS(N3)
#define DV_DLLR LS(N4)
#define DV_PCT  LS(N5)
#define DV_CRT  LS(N6)
#define DV_AMPS LS(N7)
#define DV_STAR LS(N8)
#define DV_LPAR LS(N9)
#define DV_RPAR LS(N0)
