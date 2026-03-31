#include <iostream>
#include <cstdlib>
#define NULL __null
typedef struct Node {
    int ch;
    struct Node *pred;
    struct Node *next;
} Node;

Node *head = NULL;
Node *tail = NULL;

#ifdef __cplusplus
extern "C" {
#endif


    void otchist(void) {
        Node *tmp;
        while (head != NULL) {
            tmp = head;
            head = head->next;
            free(tmp);
        }
        tail = NULL;
    }

    void dobav(int x, int opr) {
        Node *temp = (Node*)malloc(sizeof(Node));
        temp->ch = x;
        temp->pred = NULL;
        temp->next = NULL;

        if (head == NULL) {
            head = temp;
            tail = temp;
        } else if (opr == 1) {
            temp->next = head;
            head->pred = temp;
            head = temp;
        } else {
            temp->pred = tail;
            tail->next = temp;
            tail = temp;
        }
    }

    bool pust(void) {
        return (head == NULL);
    }

    int kolvo(void) {
        int cnt = 0;
        Node *indic = head;
        while (indic != NULL) {
            cnt++;
            indic = indic->next;
        }
        return cnt;
    }

    int elem(int x) {
        int pos = 0;
        Node *indic = head;
        while (indic != NULL) {
            pos++;
            if (indic->ch == x) return pos;
            indic = indic->next;
        }
        return -1;
    }

#ifdef __cplusplus
}
#endif
